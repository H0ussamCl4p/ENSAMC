---
title: "QCM 4 : Extrema, fonctions implicites et inversion locale"
---

# QCM 4 : Extrema, fonctions implicites et inversion locale

### Question 1
Soit `f : U ⊂ ℝ² → ℝ` de classe `C²` et `a ∈ U` un point critique (`∇f(a) = 0`). On note `r = ∂²f/∂x²(a)`, `s = ∂²f/∂x∂y(a)`, `t = ∂²f/∂y²(a)` et `Δ = rt - s²` le déterminant de la hessienne `H_f(a)`. Quand `a` est-il un minimum local strict ?

1. `Δ < 0` et `r > 0`
2. `Δ > 0` et `r > 0`
3. `Δ > 0` et `r < 0`
4. `Δ = 0` et `r > 0`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`Δ > 0` et `r > 0`).**  
Lorsque `Δ = det H_f(a) > 0` et `r > 0`, la matrice hessienne est définie positive, donc `a` est un minimum local strict. Si `Δ > 0` et `r < 0`, c'est un maximum local strict ; si `Δ < 0`, c'est un point selle ; si `Δ = 0`, le critère ne permet pas de conclure.

</details>

---

### Question 2
Soit `f(x, y) = 5x² - 6xy + 2x + 2y² - 2y + 1`. Quel est son unique point critique et quelle est sa nature ?

1. `(1, 2)`, un minimum local
2. `(1, 2)`, un point selle
3. `(0, 0)`, un minimum local
4. `(2, 1)`, un maximum local

<details>
<summary>Voir la réponse</summary>

**Réponse : 1 (`(1, 2)`, un minimum local).**  
On résout `∇f(x, y) = (10x - 6y + 2, -6x + 4y - 2) = (0, 0)`. La deuxième équation donne `2y = 3x + 1`, puis `10x - 3(3x + 1) + 2 = 0 ⇒ x = 1` et `y = 2`. La hessienne vaut `[[10, -6], [-6, 4]]`, d'où `r = 10 > 0` et `Δ = 40 - 36 = 4 > 0` : c'est un minimum local (et même global).

</details>

---

### Question 3
Soit `f(x, y) = y - 4x² + 3xy - y²`. Quelle est la nature de son unique point critique ?

1. Un minimum local
2. Un maximum local
3. Un point selle
4. Le critère hessien ne conclut pas (`Δ = 0`)

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (Un maximum local).**  
La matrice hessienne constante vaut `H_f = [[-8, 3], [3, -2]]`. On a `r = -8 < 0` et `Δ = (-8)(-2) - 3² = 16 - 9 = 7 > 0`, donc l'unique point critique `(3/7, 8/7)` est un maximum local (et global).

</details>

---

### Question 4
Soit `h(x, y) = 2x² + 2y² + x + 2y`. Quel est son unique point critique et quelle est sa nature ?

1. `(-1/4, -1/2)`, minimum global
2. `(1/4, 1/2)`, minimum global
3. `(-1/4, -1/2)`, point selle
4. `(-1/2, -1/4)`, maximum global

<details>
<summary>Voir la réponse</summary>

**Réponse : 1 (`(-1/4, -1/2)`, minimum global).**  
`∇h(x, y) = (4x + 1, 4y + 2) = (0, 0)` donne `x = -1/4` et `y = -1/2`. De plus, `h(x, y) = 2(x + 1/4)² + 2(y + 1/2)² - 5/8 ≥ -5/8 = h(-1/4, -1/2)` pour tout `(x, y) ∈ ℝ²`, donc c'est un minimum global.

</details>

---

### Question 5
On considère `f(x, y) = (x + y)² - x³ + x⁴`. En son point critique `(0, 0)`, la hessienne est `[[2, 2], [2, 2]]` de déterminant `Δ = 0`. Quelle est la vraie nature de `(0, 0)` ?

1. Un minimum local car `r = 2 > 0`
2. Un maximum local
3. Ni minimum ni maximum (point selle), car `f(x, -x) = -x³ + x⁴` change de signe au voisinage de `0`
4. `(0, 0)` n'est pas un point critique

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (Ni minimum ni maximum, car `f(x, -x) = -x³ + x⁴` change de signe).**  
Comme `Δ = 0`, le critère du cours ne conclut pas. Sur la droite `y = -x`, `g(x) = f(x, -x) = x³(x - 1)` est strictement positif pour `x < 0` proche de `0` et strictement négatif pour `0 < x < 1`. Comme `f(0, 0) = 0`, `(0, 0)` n'est pas un extremum.

</details>

---

### Question 6
Soit `f : D → ℝ` de classe `C²` sur un ouvert convexe `D ⊂ ℝⁿ`. Si la matrice hessienne `H_f(x)` est définie positive pour tout `x ∈ D`, que peut-on affirmer ?

1. `f` est strictement convexe et tout minimum local est un minimum global unique
2. `f` admet nécessairement au moins deux minima locaux
3. `f` n'a aucun point critique sur `D`
4. `f` est une fonction linéaire

<details>
<summary>Voir la réponse</summary>

**Réponse : 1 (`f` est strictement convexe et tout minimum local est un minimum global unique).**  
Si `H_f(x)` est définie positive sur un convexe `D`, alors `f` est strictement convexe sur `D`. Par convexité stricte, tout minimum local est automatiquement l'unique minimum global de `f` sur `D`.

</details>

---

### Question 7
Soit `F : U ⊂ ℝ² → ℝ` de classe `C¹` telle que `F(a, b) = 0`. Quelle condition supplémentaire du théorème des fonctions implicites garantit l'existence d'une fonction `y = φ(x)` de classe `C¹` au voisinage de `a` vérifiant `F(x, φ(x)) = 0` et `φ(a) = b` ?

1. `(∂F/∂x)(a, b) ≠ 0`
2. `(∂F/∂y)(a, b) ≠ 0`
3. `(∂F/∂x)(a, b) = 0` et `(∂F/∂y)(a, b) = 0`
4. `F` doit être polynomiale

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`(∂F/∂y)(a, b) ≠ 0`).**  
Pour exprimer `y` localement en fonction de `x`, la différentielle partielle par rapport à `y`, soit `(∂F/∂y)(a, b)`, doit être inversible (non nulle). On a alors `φ'(x) = -(∂F/∂x)(x, φ(x)) / (∂F/∂y)(x, φ(x))`.

</details>

---

### Question 8
Soit `F(x, y) = 3x² + 2y³ - 6y = 0` au voisinage de `(0, 0)`. Le théorème des fonctions implicites définit `y = φ(x)` avec `φ(0) = 0`. Que vaut `φ'(0)` ?

1. `1`
2. `-1`
3. `0`
4. `1/2`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`0`).**  
On a `∂F/∂x = 6x` et `∂F/∂y = 6y² - 6`. En `(0, 0)`, `∂F/∂y(0, 0) = -6 ≠ 0`, donc le théorème s'applique et `φ'(0) = -(∂F/∂x)(0, 0) / (∂F/∂y)(0, 0) = 0 / (-6) = 0`.

</details>

---

### Question 9
La relation `x⁴ + x³y² - y + y² + y³ = 1` définit implicitement `y = φ(x)` au voisinage du point `(-1, 1)`. Que vaut `dy/dx` en `x = -1` ?

1. `1/2`
2. `-1/2`
3. `1`
4. `-1`

<details>
<summary>Voir la réponse</summary>

**Réponse : 1 (`1/2`).**  
Posons `F(x, y) = x⁴ + x³y² - y + y² + y³ - 1`. En `(-1, 1)`, `F(-1, 1) = 1 - 1 - 1 + 1 + 1 - 1 = 0`. On calcule `∂F/∂x = 4x³ + 3x²y²`, donc `∂F/∂x(-1, 1) = -4 + 3 = -1`, et `∂F/∂y = 2x³y - 1 + 2y + 3y²`, donc `∂F/∂y(-1, 1) = -2 - 1 + 2 + 3 = 2 ≠ 0`. Ainsi `dy/dx = -(-1)/2 = 1/2`.

</details>

---

### Question 10
Soit `f : U ⊂ ℝⁿ → ℝⁿ` de classe `C¹` et `a ∈ U`. Si `det(J_f(a)) ≠ 0`, que conclut le théorème d'inversion locale ?

1. `f` est un `C¹`-difféomorphisme global de `U` sur `f(U)`
2. Il existe un voisinage ouvert `V` de `a` tel que `f` induise un `C¹`-difféomorphisme de `V` sur `f(V)`
3. `f` est nécessairement linéaire au voisinage de `a`
4. `f` est injective sur tout `ℝⁿ`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (Existence d'un voisinage ouvert `V` sur lequel `f` est un `C¹`-difféomorphisme).**  
Le théorème d'inversion locale garantit une inversibilité locale (`C¹`-difféomorphisme de `V` sur `f(V)`), mais pas globale : par exemple `f(x, y) = (eˣ cos y, eˣ sin y)` a un jacobien `e^(2x) > 0` partout mais n'est pas injective sur `ℝ²`.

</details>
