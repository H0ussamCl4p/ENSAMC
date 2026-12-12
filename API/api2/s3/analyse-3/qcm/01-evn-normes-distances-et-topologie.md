---
title: "QCM 1 : EVN, normes, distances et topologie de ℝⁿ"
---

# QCM 1 : EVN, normes, distances et topologie de ℝⁿ

### Question 1
Sur `ℝⁿ`, on considère les trois normes usuelles `N₁(x) = ∑ |xᵢ|`, `N₂(x) = √(∑ xᵢ²)` et `N∞(x) = max |xᵢ|`. Quelle chaîne d'inégalités est toujours vraie pour tout `x ∈ ℝⁿ` ?

1. `N₁(x) ≤ N₂(x) ≤ N∞(x)`
2. `N∞(x) ≤ N₂(x) ≤ N₁(x) ≤ √n · N₂(x) ≤ n · N∞(x)`
3. `N₂(x) ≤ N∞(x) ≤ N₁(x) ≤ n · N₂(x)`
4. `n · N∞(x) ≤ N₁(x) ≤ √n · N₂(x)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`N∞(x) ≤ N₂(x) ≤ N₁(x) ≤ √n · N₂(x) ≤ n · N∞(x)`).**  
Pour tout `i`, `|xᵢ| ≤ N∞(x)` et `|xᵢ|² ≤ ∑ xₖ²`, d'où `N∞(x) ≤ N₂(x) ≤ N₁(x)`. L'inégalité de Cauchy-Schwarz donne `N₁(x) ≤ √n · N₂(x)`, et `N₂(x) ≤ √n · N∞(x)` donne `√n · N₂(x) ≤ n · N∞(x)`.

</details>

---

### Question 2
Parmi les applications suivantes définies sur `ℝ × ℝ`, laquelle est une distance sur `ℝ` ?

1. `d₁(x, y) = (x - y)²`
2. `d₂(x, y) = |y² - x²|`
3. `d₃(x, y) = |y³ - x³|`
4. `d₄(x, y) = |y - 2x|`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`d₃(x, y) = |y³ - x³|`).**  
La fonction `f(t) = t³` est strictement croissante (donc injective) sur `ℝ`, ce qui garantit la séparation, la symétrie et l'inégalité triangulaire. `d₁` viole l'inégalité triangulaire (`d₁(0, 2) = 4 > d₁(0, 1) + d₁(1, 2) = 2`), `d₂` viole la séparation (`d₂(-1, 1) = 0`), et `d₄` n'est pas symétrique.

</details>

---

### Question 3
On munit `ℝ` de la distance `d*(x, y) = |arctan(y) - arctan(x)|`. Que peut-on dire de `(ℝ, d*)` et de la comparaison avec la distance usuelle `d₁(x, y) = |y - x|` ?

1. `ℝ` est borné pour `d*`, et `d*` est équivalente à `d₁`
2. `ℝ` n'est pas borné pour `d*`, et `d*` n'est pas équivalente à `d₁`
3. `ℝ` est borné pour `d*`, et `d*` n'est pas équivalente à `d₁`
4. `d*` n'est pas une distance car `arctan` est bornée

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`ℝ` est borné pour `d*`, et `d*` n'est pas équivalente à `d₁`).**  
Comme `arctan(x) ∈ ]-π/2, π/2[`, on a `d*(x, y) < π` pour tous `x, y ∈ ℝ`, donc `ℝ` est borné pour `d*`. Si `d₁` et `d*` étaient équivalentes, il existerait `α > 0` tel que `α|y - x| ≤ |arctan(y) - arctan(x)| < π`, impossible lorsque `|y - x| → +∞`.

</details>

---

### Question 4
On munit `ℝ` de la distance `d(x, y) = |arctan(x³) - arctan(y³)|`. Pour `r > 0`, que vaut la boule ouverte `B(0, r)` ?

1. Toujours `]-tan(r)^(1/3), tan(r)^(1/3)[` pour tout `r > 0`
2. `]-∛(tan r), ∛(tan r)[` si `0 < r < π/2`, et `ℝ` si `r ≥ π/2`
3. `]-r, r[` si `0 < r < π/2`, et `∅` si `r ≥ π/2`
4. `]-arctan(r), arctan(r)[` pour tout `r > 0`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`]-∛(tan r), ∛(tan r)[` si `0 < r < π/2`, et `ℝ` si `r ≥ π/2`).**  
On résout `|arctan(x³)| < r`. Comme `|arctan(x³)| < π/2` pour tout `x ∈ ℝ`, l'inégalité est toujours vérifiée si `r ≥ π/2` (`B(0, r) = ℝ`). Si `0 < r < π/2`, on obtient `-tan(r) < x³ < tan(r)`, soit `x ∈ ]-∛(tan r), ∛(tan r)[`.

</details>

---

### Question 5
Soient `a > 0` et `b > 0`, et la norme sur `ℝ²` définie par `N(x, y) = √(a²x² + b²y²)`. Quelles constantes optimales `p` et `q` vérifient `p · N₂(x, y) ≤ N(x, y) ≤ q · N₂(x, y)` pour tout `(x, y) ∈ ℝ²` ?

1. `p = a` et `q = b`
2. `p = min(a, b)` et `q = max(a, b)`
3. `p = min(a², b²)` et `q = max(a², b²)`
4. `p = 1/(a + b)` et `q = a + b`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`p = min(a, b)` et `q = max(a, b)`).**  
On a `min(a, b)² (x² + y²) ≤ a²x² + b²y² ≤ max(a, b)² (x² + y²)`. En prenant la racine carrée, on obtient `min(a, b) · N₂(x, y) ≤ N(x, y) ≤ max(a, b) · N₂(x, y)`.

</details>

---

### Question 6
Dans un espace vectoriel normé `E`, quelle propriété topologique est fausse en général ?

1. Toute intersection quelconque de fermés est un fermé
2. Toute réunion finie de fermés est un fermé
3. Toute réunion quelconque de fermés est un fermé
4. Tout sous-ensemble fini de `E` est un fermé

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (Toute réunion quelconque de fermés est un fermé).**  
Par passage au complémentaire, une réunion quelconque d'ouverts est ouverte, mais une réunion infinie de fermés n'est pas nécessairement fermée : par exemple `⋃_(n≥1) [1/n, 1] = ]0, 1]`, qui n'est pas fermé dans `ℝ`.

</details>

---

### Question 7
Soit `C = {(x, y) ∈ ℝ² : x² - y² ≥ 1 et x² + y² < 2}`. Quelle affirmation est vraie ?

1. `C` est fermé car `x² - y² ≥ 1` est une inégalité large
2. `C` est ouvert car `x² + y² < 2` est une inégalité stricte
3. `C` n'est pas fermé car la suite `uₙ = (√2 - 1/n, 0)` appartient à `C` (pour `n` assez grand) mais converge vers `(√2, 0) ∉ C`
4. `C` est compact car il est inclus dans le disque fermé de rayon `√2`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`C` n'est pas fermé car `uₙ = (√2 - 1/n, 0)` converge vers `(√2, 0) ∉ C`).**  
Pour `n ≥ 3`, `1 ≤ (√2 - 1/n)² < 2`, donc `uₙ ∈ C`. Sa limite `(√2, 0)` vérifie `x² + y² = 2`, donc `(√2, 0) ∉ C`. `C` ne contient pas toutes les limites de ses suites convergentes, il n'est donc ni fermé ni compact.

</details>

---

### Question 8
Parmi les sous-ensembles suivants de `ℝᵖ`, lequel n'est pas compact ?

1. Le pavé `[a₁, b₁] × [a₂, b₂] × ... × [aₚ, bₚ]`
2. La boule fermée `B_f(a, r)` de centre `a ∈ ℝᵖ` et de rayon `r > 0`
3. `A = {aₙ : n ∈ ℕ} ∪ {a}`, où `(aₙ)` est une suite de `ℝᵖ` convergeant vers `a`
4. `ℤ` considéré comme sous-ensemble de `ℝ`

<details>
<summary>Voir la réponse</summary>

**Réponse : 4 (`ℤ` dans `ℝ`).**  
Dans `ℝᵖ` (dimension finie), un ensemble est compact si et seulement s'il est fermé et borné. `ℤ` est fermé dans `ℝ` mais n'est pas borné, il n'est donc pas compact. Les trois autres sont fermés et bornés.

</details>

---

### Question 9
On considère la suite vectorielle dans `ℝ²` définie par `Uₙ₊₁ = A · Uₙ` avec `A = diag(1/2, 1/4)`. Quelle est sa limite lorsque `n → +∞` ?

1. Elle converge seulement si `U₀ = (0, 0)`
2. Elle diverge pour tout `U₀ ≠ (0, 0)`
3. Elle converge vers `(1, 1)` pour tout `U₀`
4. Elle converge vers `(0, 0)` pour tout vecteur initial `U₀ ∈ ℝ²`

<details>
<summary>Voir la réponse</summary>

**Réponse : 4 (Elle converge vers `(0, 0)` pour tout `U₀ ∈ ℝ²`).**  
Par récurrence, si `U₀ = (x₀, y₀)`, alors `Uₙ = (x₀ / 2ⁿ, y₀ / 4ⁿ)`. Chaque composante tend vers `0` quand `n → +∞`, donc `Uₙ → (0, 0)` pour tout `U₀`.

</details>

---

### Question 10
Quelle est l'adhérence de `E = {π + 1/n : n ∈ ℕ*}` dans `ℝ` muni de la distance usuelle (ou de la distance `d(x, y) = |arctan(x³) - arctan(y³)|`) ?

1. `E` lui-même
2. `E ∪ {π}`
3. `[π, π + 1]`
4. `{π}`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`E ∪ {π}`).**  
La suite `xₙ = π + 1/n` d'éléments de `E` converge vers `π` (y compris pour `d`, car `t ↦ arctan(t³)` est un homéomorphisme de `ℝ` sur `]-π/2, π/2[`). Tous les autres points de `E` sont isolés, donc l'adhérence est exactement `E ∪ {π}`.

</details>
