# Contribuer

Merci de partager tes cours, exercices et corrections avec les autres étudiants. Les contributions se font par pull request (PR) : elles sont relues avant d'être ajoutées au site.

## Choisir une contribution

Tu peux contribuer à n'importe quel cycle, filière, semestre ou module. Parcours les [issues ouvertes](https://github.com/H0ussamCl4p/ENSAMC/issues) pour trouver une tâche. Si une issue t'intéresse, commente-la pour indiquer que tu la prends. Pour proposer une nouvelle ressource ou poser une question, ouvre une issue. Pour une petite correction évidente, tu peux directement envoyer une PR.

Avant de commencer, vérifie qu'une ressource équivalente n'existe pas déjà dans le dépôt.

## Envoyer une contribution avec un fork

Si tu n'as pas les droits d'écriture sur le dépôt, utilise un fork :

1. Sur [ENSAMC](https://github.com/H0ussamCl4p/ENSAMC), clique sur **Fork**.
2. Clone ton fork et crée une branche de travail. Remplace `<ton-compte>` par ton nom d'utilisateur GitHub et choisis un nom de branche qui décrit ta contribution.

   ```bash
   git clone https://github.com/<ton-compte>/ENSAMC.git
   cd ENSAMC
   git remote add upstream https://github.com/H0ussamCl4p/ENSAMC.git
   git switch -c ajout-ressources-cours
   ```

3. Ajoute les ressources et vérifie le résultat localement (voir **Prévisualiser le site** ci-dessous).
4. Remplace `<chemin-des-fichiers-modifies>` par les chemins des fichiers que tu veux inclure, puis enregistre et pousse ta branche :

   ```bash
   git add <chemin-des-fichiers-modifies>
   git commit -m "Add course resources"
   git push -u origin ajout-ressources-cours
   ```

5. Depuis GitHub, ouvre une PR de ta branche vers `H0ussamCl4p/ENSAMC:main`. Ajoute un lien vers l'issue concernée, par exemple `Closes #123` si la PR termine entièrement l'issue, ou `Relates to #123` si le travail est partiel.

Tu peux aussi ouvrir une PR en brouillon si tu veux commencer une contribution et demander des retours avant qu'elle soit terminée.

## Où mettre les fichiers

La structure générale est :

```text
<cycle>/<niveau-ou-filiere>/<semestre>/<module>/<type>/
```

- Cycle : `API`, `CI` ou `Master`.
- Niveau ou filière : `api1`, `api2`, `cs2c`, `iagi`, `gsi`..., ou `tronc-commun` pour un module suivi par toutes les filières.
- Semestre : `s1`, `s2`, etc., selon le programme officiel.
- Module : nom officiel du module, en minuscules sans accents, par exemple `ingenierie-de-developpement-web`.
- Type : `cours/`, `td/tdN/`, `tp/tpN/`, `exercices/`, `projet/`, `examens/` ou `assets/` pour les images.

Exemple pour un cours du CI :

```text
CI/iagi/s2/ingenierie-de-developpement-web/cours/
```

Un module commun à toutes les filières du CI va dans `CI/tronc-commun/`. Un module partagé par quelques filières doit être stocké une seule fois, puis lié depuis les pages des autres filières. Consulte les pages de programme et les dossiers existants avant de créer une nouvelle structure.

Pour chaque nouveau module, ajoute un `README.md` avec le nom officiel dans son `title:` et des liens ou une courte description des ressources.

## Noms et formats de fichiers

- Utilise des minuscules, sans accents ni espaces, avec des tirets entre les mots : `td/td1/enonce.pdf`, `td/td1/correction.md`.
- Ajoute un préfixe `00-`, `01-`, etc. lorsque l'ordre de lecture est important.
- Utilise des noms qui indiquent clairement le contenu, le module et, si utile, l'année ou la date.
- Ne partage que des documents que tu as le droit de redistribuer. Indique leur source et leur auteur dans la PR. N'ajoute pas de données personnelles d'étudiants.

Pour un fichier Markdown, ajoute un en-tête au début :

```yaml
---
title: "TD1: Introduction"
date: 2025-10-01
author: Prénom NOM
tags: [ci, s2]
---
```

Pour les images, utilise la syntaxe Markdown classique avec un chemin vers `assets/`, pas la syntaxe `![[...]]` d'Obsidian.

## Prévisualiser le site

Le site est généré par [vault-site](https://github.com/H0ussamCl4p/vault-site). Clone-le à côté de ce dépôt, puis installe ses dépendances une fois et génère le site :

```bash
git clone https://github.com/H0ussamCl4p/vault-site.git
cd vault-site
python -m pip install -r requirements.txt
python build_site.py ../ENSAMC
```

Pour lancer la prévisualisation locale :

```bash
python -m http.server 8000 --directory ../ENSAMC/_site
```

Ouvre ensuite <http://localhost:8000/>. Après chaque modification, relance `python build_site.py ../ENSAMC` et actualise la page.
