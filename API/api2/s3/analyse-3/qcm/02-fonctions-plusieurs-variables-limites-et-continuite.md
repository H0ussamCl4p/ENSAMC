---
title: "QCM 2 : Fonctions de plusieurs variables, limites et continuité"
---

# QCM 2 : Fonctions de plusieurs variables, limites et continuité

### Question 1
Quel est le domaine de définition `D_f` de la fonction `f(x, y) = 1 / √(1 - x² - y²)` ?

1. Le disque fermé `{(x, y) ∈ ℝ² : x² + y² ≤ 1}`
2. Le disque ouvert `{(x, y) ∈ ℝ² : x² + y² < 1}`
3. L'extérieur du disque `{(x, y) ∈ ℝ² : x² + y² > 1}`
4. `ℝ² \ {(0, 0)}`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`{(x, y) ∈ ℝ² : x² + y² < 1}`).**  
Il faut que le radicande au dénominateur soit strictement positif : `1 - x² - y² > 0`, soit `x² + y² < 1` (la boule ouverte euclidienne `B((0, 0), 1)`).

</details>

---

### Question 2
Quelles sont les courbes de niveau `f(x, y) = c` de la fonction `f(x, y) = x² + y²` pour `c > 0` ?

1. Des paraboles d'axe `(Oy)`
2. Des droites passant par l'origine
3. Des cercles centrés à l'origine de rayon `√c`
4. Des cercles centrés à l'origine de rayon `c`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (Des cercles centrés à l'origine de rayon `√c`).**  
L'équation `x² + y² = c` avec `c > 0` est celle du cercle de centre `(0, 0)` et de rayon `√c`. Pour `c = 0`, c'est le singleton `{(0, 0)}` ; pour `c < 0`, l'ensemble est vide.

</details>

---

### Question 3
La fonction définie par `f(x, y) = (x + y) / √(x² + y²)` pour `(x, y) ≠ (0, 0)` et `f(0, 0) = 0` est-elle continue en `(0, 0)` ?

1. Oui, car `lim f(x, y) = 0` en `(0, 0)`
2. Oui, car `lim f(x, y) = 1` en `(0, 0)`
3. Non, car la limite en `(0, 0)` dépend du chemin suivi
4. Non, car la fonction n'est pas définie sur les axes

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (Non, car la limite dépend du chemin suivi).**  
En coordonnées polaires, `f(r cos θ, r sin θ) = cos θ + sin θ`, qui dépend de `θ` (par exemple `1` sur l'axe `y = 0, x > 0` et `0` sur la droite `y = -x`). La limite en `(0, 0)` n'existe donc pas.

</details>

---

### Question 4
Soit `f(x, y) = (|y| / x²) · exp(-|y| / x²)` pour `x ≠ 0` et `f(0, y) = 0`. La limite de `f` le long de toute droite `y = λx` (`λ ∈ ℝ`) vaut `0` en `(0, 0)`. Que peut-on en conclure ?

1. `f` est continue en `(0, 0)` car la limite est la même sur toutes les droites
2. `f` n'admet pas de limite en `(0, 0)` car sur la parabole `y = x²`, `f(x, x²) = e⁻¹ ≠ 0`
3. `f` tend vers `e⁻¹` en `(0, 0)`
4. `f` tend vers `+∞` sur la parabole `y = x²`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`f` n'admet pas de limite en `(0, 0)` car `f(x, x²) = e⁻¹ ≠ 0`).**  
Avoir la même limite le long de toutes les droites passant par `(0, 0)` ne suffit pas à prouver l'existence d'une limite. Ici, pour `y = x²` (`x ≠ 0`), `|y|/x² = 1`, donc `f(x, x²) = 1 · e⁻¹ = e⁻¹ ≠ 0`.

</details>

---

### Question 5
Que vaut la limite en `(0, 0)` de `f(x, y) = (1 - cos(xy)) / (x²y²)` (pour `xy ≠ 0`) ?

1. `0`
2. `1/2`
3. `1`
4. Elle n'existe pas

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`1/2`).**  
En posant `u = xy`, on a `u → 0` quand `(x, y) → (0, 0)`. Or `(1 - cos u) / u² → 1/2` quand `u → 0` (car `1 - cos u ~ u² / 2`).

</details>

---

### Question 6
Étudier la limite en `(0, 0)` de `s(x, y) = x y² / (x² + y⁴)`. Quelle affirmation est correcte ?

1. La limite vaut `0` car le numérateur est de degré `3`
2. La limite vaut `1/2`
3. Elle n'existe pas, car `s(0, y) = 0` mais `s(y², y) = 1/2`
4. La limite vaut `+∞`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (Elle n'existe pas, car `s(0, y) = 0` mais `s(y², y) = 1/2`).**  
Sur l'axe `x = 0` (`y ≠ 0`), `s(0, y) = 0 → 0`. Sur la parabole `x = y²` (`y ≠ 0`), `s(y², y) = y⁴ / (y⁴ + y⁴) = 1/2`. Les deux limites diffèrent, donc `s` n'a pas de limite en `(0, 0)`.

</details>

---

### Question 7
Soit `g(x, y) = (x² + xy) / √(x² + y²)` pour `(x, y) ≠ (0, 0)` et `g(0, 0) = 0`. La fonction `g` est-elle continue en `(0, 0)` ?

1. Non, car la limite dépend de `θ` en polaires
2. Oui, car `|g(r cos θ, r sin θ)| ≤ 2r → 0 = g(0, 0)`
3. Non, car `g(x, 0) = x` ne tend pas vers `0`
4. Oui, mais uniquement si l'on se restreint au premier quadrant

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (Oui, car `|g(r cos θ, r sin θ)| ≤ 2r → 0`).**  
En coordonnées polaires, `g(r cos θ, r sin θ) = r (cos² θ + cos θ sin θ)`. Comme `|cos² θ + cos θ sin θ| ≤ 2`, on a `|g(x, y)| ≤ 2r → 0` indépendamment de `θ`, donc `g` est continue en `(0, 0)`.

</details>

---

### Question 8
Soit `α ∈ ℝ` et `f(x, y) = ln(1 + x² + y²) / (x² + y²)` pour `(x, y) ≠ (0, 0)`, `f(0, 0) = α`. Pour quelle valeur de `α` la fonction `f` est-elle continue sur `ℝ²` tout entier ?

1. `α = 0`
2. `α = 1`
3. `α = e`
4. Aucune valeur de `α` ne rend `f` continue en `(0, 0)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`α = 1`).**  
Sur `ℝ² \ {(0, 0)}`, `f` est continue comme quotient de fonctions continues à dénominateur non nul. En posant `u = x² + y² → 0⁺`, `ln(1 + u) / u → 1`. Ainsi `f` est continue en `(0, 0)` (et donc sur `ℝ²`) si et seulement si `α = 1`.

</details>

---

### Question 9
Soit `h(x, y) = (x² + y²) · sin(1 / √(x² + y²))` pour `(x, y) ≠ (0, 0)` et `h(0, 0) = 0`. Quelle est la limite de `h(x, y)` en `(0, 0)` ?

1. Elle n'existe pas à cause de `sin(1/r)` qui oscille
2. `1`
3. `0`
4. `+∞`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`0`).**  
Pour tout `(x, y) ≠ (0, 0)`, `|sin(1 / √(x² + y²))| ≤ 1`, donc `0 ≤ |h(x, y)| ≤ x² + y² → 0`. Par le théorème des gendarmes, `lim_(0,0) h(x, y) = 0`.

</details>

---

### Question 10
Peut-on prolonger par continuité en `(0, 0)` la fonction `g(x, y) = (x² + y²)^x` définie pour `(x, y) ≠ (0, 0)` ?

1. Oui, en posant `g(0, 0) = 0`
2. Oui, en posant `g(0, 0) = 1`
3. Non, car `g(x, 0) = |x|^(2x) → 1` mais `g(x, e^(-1/x))` ne tend pas vers `1`
4. Non, car `x² + y²` peut être négatif

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (Non, car la limite dépend du chemin).**  
On écrit `g(x, y) = exp(x · ln(x² + y²))`. Le long de `y = 0`, `g(x, 0) = exp(2x ln|x|) → e⁰ = 1`. Le long de `y = e^(-1/x)` avec `x → 0⁺`, `x · ln(x² + e^(-2/x)) ~ x · (-2/x) = -2`, donc `g(x, y) → e⁻² ≠ 1`.

</details>
