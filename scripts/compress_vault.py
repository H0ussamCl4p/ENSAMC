"""Compress PDFs, PowerPoint decks (.pptx/.ppsx), and images across API/, CI/, Master/.

Uses PyMuPDF (fitz) + Pillow:
- PDFs: lossless structural optimization (garbage=4, deflate, use_objstms=True, scrub) +
  perceptual downsampling of oversized embedded raster images (>1600px -> progressive JPEG Q72).
- PPTX/PPSX: downscales oversized images inside ppt/media/ (>1600px -> progressive JPEG Q78)
  and repacks with DEFLATE level 9 (leaves videos and XML untouched).
- Standalone JPG/PNG: downscales >1600px and re-encodes with progressive JPEG Q78 / optimized PNG.

Safety: never replaces a file unless the compressed output is strictly smaller (by >=5%)
and preserves the exact page count (for PDFs) or valid archive structure (for PPTX/PPSX).
"""
import io
import os
import sys
import zipfile
from concurrent.futures import ProcessPoolExecutor, as_completed

import fitz
from PIL import Image

fitz.TOOLS.mupdf_display_errors(False)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECTIONS = ["API", "CI", "Master"]
MAX_DIM = 1600
PDF_JPEG_Q = 72
IMG_JPEG_Q = 78


def is_grayscale(img: Image.Image) -> bool:
    if img.mode == "L":
        return True
    if img.mode not in ("RGB", "RGBA"):
        return False
    small = img.convert("RGB").resize((32, 32))
    px = list(small.getdata())
    diffs = sum(1 for r, g, b in px if max(abs(r - g), abs(g - b), abs(r - b)) > 14)
    return diffs < len(px) * 0.05


def compress_image_bytes(data: bytes, max_dim: int, quality: int, keep_png: bool = False):
    try:
        im = Image.open(io.BytesIO(data))
        im.load()
    except Exception:
        return None
    w, h = im.size
    has_alpha = im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info)
    scale = min(1.0, max_dim / max(w, h)) if max(w, h) > max_dim else 1.0
    if scale < 1.0:
        im = im.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.LANCZOS)

    out = io.BytesIO()
    if keep_png and has_alpha:
        im.save(out, format="PNG", optimize=True, compress_level=9)
        ext = "png"
    else:
        if is_grayscale(im):
            im = im.convert("L")
        else:
            im = im.convert("RGB")
        im.save(out, format="JPEG", quality=quality, optimize=True, progressive=True)
        ext = "jpg"
    res = out.getvalue()
    return (res, ext) if len(res) < len(data) * 0.92 else None


def compress_pdf(path: str):
    orig = os.path.getsize(path)
    if orig < 200 * 1024:
        return (path, orig, orig, "skip-small")
    tmp = path + ".opt.tmp"
    try:
        doc = fitz.open(path)
        n_pages = len(doc)
        if n_pages == 0 or doc.is_encrypted:
            doc.close()
            return (path, orig, orig, "skip-enc")

        seen_xrefs = set()
        for page in doc:
            for info in page.get_images(full=True):
                xref = info[0]
                smask = info[1]
                if xref in seen_xrefs or smask != 0:
                    continue
                seen_xrefs.add(xref)
                try:
                    raw = doc.extract_image(xref)
                except Exception:
                    continue
                img_bytes = raw.get("image")
                if not img_bytes or len(img_bytes) < 60 * 1024:
                    continue
                if raw.get("width", 0) < 200 and raw.get("height", 0) < 200:
                    continue
                comp = compress_image_bytes(img_bytes, MAX_DIM, PDF_JPEG_Q, keep_png=False)
                if comp and comp[1] == "jpg":
                    try:
                        page.replace_image(xref, stream=comp[0])
                    except Exception:
                        pass

        try:
            doc.scrub(metadata=True, xml_metadata=True, thumbnails=True,
                      attached_files=False, embedded_files=False, javascript=False)
        except Exception:
            pass
        doc.save(tmp, garbage=4, deflate=True, clean=True, use_objstms=True)
        doc.close()

        # Verify page count
        chk = fitz.open(tmp)
        ok = len(chk) == n_pages
        chk.close()
        new_sz = os.path.getsize(tmp)
        if ok and new_sz < orig * 0.95:
            os.replace(tmp, path)
            return (path, orig, new_sz, "pdf-ok")
        os.remove(tmp)
        return (path, orig, orig, "pdf-noop")
    except Exception as e:
        if os.path.exists(tmp):
            try:
                os.remove(tmp)
            except Exception:
                pass
        return (path, orig, orig, f"pdf-err:{e}")


def compress_pptx(path: str):
    orig = os.path.getsize(path)
    if orig < 1024 * 1024:
        return (path, orig, orig, "skip-small")
    tmp = path + ".opt.tmp"
    try:
        with zipfile.ZipFile(path, "r") as zin, zipfile.ZipFile(tmp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                low = item.filename.lower()
                if low.startswith("ppt/media/") and low.endswith((".jpg", ".jpeg", ".png")) and len(data) > 80 * 1024:
                    is_png = low.endswith(".png")
                    comp = compress_image_bytes(data, MAX_DIM, IMG_JPEG_Q, keep_png=is_png)
                    # Only replace if format stays identical so XML rels never break
                    if comp and ((is_png and comp[1] == "png") or (not is_png and comp[1] == "jpg")):
                        data = comp[0]
                ctype = zipfile.ZIP_STORED if low.endswith((".mp4", ".wmv", ".mkv", ".jpg", ".jpeg", ".png")) else zipfile.ZIP_DEFLATED
                zout.writestr(item.filename, data, compress_type=ctype)
        new_sz = os.path.getsize(tmp)
        if new_sz < orig * 0.95:
            os.replace(tmp, path)
            return (path, orig, new_sz, "pptx-ok")
        os.remove(tmp)
        return (path, orig, orig, "pptx-noop")
    except Exception as e:
        if os.path.exists(tmp):
            try:
                os.remove(tmp)
            except Exception:
                pass
        return (path, orig, orig, f"pptx-err:{e}")


def compress_standalone_img(path: str):
    orig = os.path.getsize(path)
    if orig < 150 * 1024:
        return (path, orig, orig, "skip-small")
    is_png = path.lower().endswith(".png")
    data = open(path, "rb").read()
    comp = compress_image_bytes(data, MAX_DIM, IMG_JPEG_Q, keep_png=is_png)
    if comp and ((is_png and comp[1] == "png") or (not is_png and comp[1] == "jpg")):
        with open(path, "wb") as f:
            f.write(comp[0])
        return (path, orig, len(comp[0]), "img-ok")
    return (path, orig, orig, "img-noop")


def worker(path: str):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".pdf":
        return compress_pdf(path)
    if ext in (".pptx", ".ppsx"):
        return compress_pptx(path)
    if ext in (".jpg", ".jpeg", ".png"):
        return compress_standalone_img(path)
    return (path, 0, 0, "skip")


def main():
    targets = []
    for sec in SECTIONS:
        base = os.path.join(ROOT, sec)
        if not os.path.isdir(base):
            continue
        for r, _, fs in os.walk(base):
            for f in fs:
                ext = os.path.splitext(f)[1].lower()
                if ext in (".pdf", ".pptx", ".ppsx", ".jpg", ".jpeg", ".png"):
                    targets.append(os.path.join(r, f))

    before = 0
    after = 0
    changed = 0
    errors = []
    workers = max(2, min(8, (os.cpu_count() or 4)))
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(worker, p) for p in targets]
        for fut in as_completed(futs):
            p, o, n, st = fut.result()
            before += o
            after += n
            if o != n:
                changed += 1
            if "err:" in st:
                errors.append((os.path.relpath(p, ROOT), st))

    saved = (before - after) / 1048576
    pct = (before - after) * 100 / before if before else 0
    print(f"Processed {len(targets)} files: {changed} compressed")
    print(f"Before: {before/1048576:.1f} MB -> After: {after/1048576:.1f} MB (saved {saved:.1f} MB, -{pct:.1f}%)")
    if errors:
        print(f"Errors ({len(errors)}):", errors[:10])


if __name__ == "__main__":
    sys.exit(main())
