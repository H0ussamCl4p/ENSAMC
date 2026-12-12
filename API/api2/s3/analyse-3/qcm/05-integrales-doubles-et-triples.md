---
title: "QCM 5 : Intégrales doubles et triples"
---

# QCM 5 : Intégrales doubles et triples

### Question 1
Si le domaine `D ⊂ ℝ²` est symétrique par rapport à l'axe des ordonnées `(Oy)` et si `f` est impaire en `x` (c'est-à-dire `f(-x, y) = -f(x, y)`), que vaut `∬_D f(x, y) dx dy` ?

1. `0`
2. `∬_D |f(x, y)| dx dy`
3. `2 ∬_(D ∩ {x ≥ 0}) f(x, y) dx dy`
4. Cela dépend de la fonction `f`

<details>
<summary>Voir la réponse</summary>

**Réponse : 1 (`0`).**  
Par le changement de variable `(u, v) = (-x, y)` de jacobien `|-1| = 1`, qui laisse `D` invariant, on obtient `I = ∬_D f(-u, v) du dv = -I`, d'où `I = 0`.

</details>

---

### Question 2
Soit `D = {(x, y) ∈ ℝ² : x² + y² ≤ 1}` le disque unité. Que vaut `∬_D x³ dx dy` ?

1. `π`
2. `0`
3. `1/4`
4. `2π`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`0`).**  
Le disque unité `D` est symétrique par rapport à l'axe `(Oy)` et la fonction `f(x, y) = x³` vérifie `f(-x, y) = -f(x, y)`. L'intégrale vaut donc immédiatement `0`.

</details>

---

### Question 3
Soit `D = {(x, y) ∈ ℝ² : 1 ≤ x² + y² ≤ 4, y ≥ 0}`. Comment ce domaine s'écrit-il en coordonnées polaires `(r, θ)` ?

1. `r ∈ [1, 2]` et `θ ∈ [0, 2π]`
2. `r ∈ [1, 2]` et `θ ∈ [0, π]`
3. `r ∈ [1, 4]` et `θ ∈ [0, π]`
4. `r ∈ [1, 4]` et `θ ∈ [0, π/2]`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`r ∈ [1, 2]` et `θ ∈ [0, π]`).**  
On a `x² + y² = r²`, donc `1 ≤ r² ≤ 4` équivaut à `1 ≤ r ≤ 2` (car `r ≥ 0`). La condition `y = r sin θ ≥ 0` impose `sin θ ≥ 0`, soit `θ ∈ [0, π]`.

</details>

---

### Question 4
Que vaut le déterminant jacobien `|det J|` pour les changements de variables usuels : polaires `(r, θ)` dans `ℝ²`, cylindriques `(r, θ, z)` dans `ℝ³`, et sphériques `(ρ, φ, θ)` (`z = ρ cos φ`) dans `ℝ³` ?

1. Polaires : `1`, cylindriques : `r`, sphériques : `ρ²`
2. Polaires : `r`, cylindriques : `r`, sphériques : `ρ² sin φ`
3. Polaires : `r²`, cylindriques : `r`, sphériques : `ρ sin φ`
4. Polaires : `r`, cylindriques : `r²`, sphériques : `ρ² cos φ`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (Polaires : `r`, cylindriques : `r`, sphériques : `ρ² sin φ`).**  
L'élément d'aire en polaires est `dx dy = r dr dθ`, l'élément de volume en cylindriques est `dx dy dz = r dr dθ dz`, et en sphériques (`x = ρ sin φ cos θ`, `y = ρ sin φ sin θ`, `z = ρ cos φ`) il vaut `dx dy dz = ρ² sin φ dρ dφ dθ`.

</details>

---

### Question 5
Par le théorème de Fubini sur le rectangle `Δ = [0, 1] × [1, 2]`, que vaut `∬_Δ x y · e^(-x² + y) dx dy` ?

1. `(1/2)(1 - e⁻¹) · e²`
2. `(1/2)(1 - e⁻¹) · (e² - e)`
3. `(1 - e⁻¹) · e²`
4. `(1/2)(1 + e⁻¹) · e²`

<details>
<summary>Voir la réponse</summary>

**Réponse : 1 (`(1/2)(1 - e⁻¹) · e²`).**  
Les variables se séparent : `(∫₀¹ x e^(-x²) dx) · (∫₁² y e^y dy)`. On a `∫₀¹ x e^(-x²) dx = [-1/2 e^(-x²)]₀¹ = (1/2)(1 - e⁻¹)` et par parties `∫₁² y e^y dy = [(y - 1)e^y]₁² = 1·e² - 0 = e²`.

</details>

---

### Question 6
Quelle est l'aire du domaine plan délimité par les courbes d'équations `y = x` et `y² = x` (dans le premier quadrant, `0 ≤ x ≤ 1`) ?

1. `1/2`
2. `1/3`
3. `1/6`
4. `1/4`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`1/6`).**  
Pour `x ∈ [0, 1]`, on a `x ≤ √x`, donc l'aire vaut `∫₀¹ (√x - x) dx = [(2/3) x^(3/2) - (1/2) x²]₀¹ = 2/3 - 1/2 = 1/6`.

</details>

---

### Question 7
Pour calculer une intégrale double sur le domaine elliptique `Δ = {(x, y) : x²/a² + y²/b² ≤ 1}` (`a > 0, b > 0`), on pose `x = a r cos θ` et `y = b r sin θ` avec `r ∈ [0, 1]`, `θ ∈ [0, 2π]`. Que vaut le jacobien de ce changement de variable ?

1. `r`
2. `a b r`
3. `(a + b) r`
4. `a² b² r`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`a b r`).**  
La matrice jacobienne est `[[a cos θ, -a r sin θ], [b sin θ, b r cos θ]]`, dont le déterminant vaut `a b r (cos² θ + sin² θ) = a b r`.

</details>

---

### Question 8
En utilisant le changement de variable de la question précédente, que vaut `∬_Δ √(1 - x²/a² - y²/b²) dx dy` sur `Δ = {x²/a² + y²/b² ≤ 1}` ?

1. `(2π / 3) a b`
2. `π a b`
3. `(π / 3) a b`
4. `(4π / 3) a b`

<details>
<summary>Voir la réponse</summary>

**Réponse : 1 (`(2π / 3) a b`).**  
L'intégrale devient `a b ∫₀^(2π) dθ ∫₀¹ r √(1 - r²) dr = 2π a b · [-(1/3)(1 - r²)^(3/2)]₀¹ = (2π / 3) a b`.

</details>

---

### Question 9
Quel est le volume du solide `S = {(x, y, z) ∈ ℝ³ : x² + y² ≤ 1 et x² + y² ≤ z ≤ 4 - 3(x² + y²)}` ?

1. `π`
2. `2π`
3. `3π`
4. `4π`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`2π`).**  
En coordonnées cylindriques, `V = ∫₀^(2π) dθ ∫₀¹ r [ (4 - 3r²) - r² ] dr = 2π ∫₀¹ (4r - 4r³) dr = 2π [2r² - r⁴]₀¹ = 2π (2 - 1) = 2π`.

</details>

---

### Question 10
On considère `I = ∭_Δ dx dy dz / √(x² + y² + z²)` sur le domaine `Δ = {(x, y, z) : x ≥ 0, y ≥ 0, z ≥ 0, R₁² ≤ x² + y² + z² ≤ R₂²}` (`0 ≤ R₁ < R₂`). En passant en coordonnées sphériques (`θ ∈ [0, π/2]`, `φ ∈ [0, π/2]`, `ρ ∈ [R₁, R₂]`), que vaut `I` ?

1. `(π / 4) (R₂² - R₁²)`
2. `(π / 2) (R₂² - R₁²)`
3. `π (R₂² - R₁²)`
4. `(π / 4) (R₂ - R₁)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 1 (`(π / 4) (R₂² - R₁²)`).**  
En sphériques, `(dx dy dz) / ρ = (ρ² sin φ / ρ) dρ dφ dθ = ρ sin φ dρ dφ dθ`. On intègre séparément : `(∫₀^(π/2) dθ) · (∫₀^(π/2) sin φ dφ) · (∫_(R₁)^(R₂) ρ dρ) = (π/2) · 1 · (R₂² - R₁²)/2 = (π / 4)(R₂² - R₁²)`.

</details>
