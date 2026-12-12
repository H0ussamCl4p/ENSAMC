---
title: "QCM 3 : Calcul différentiel, jacobienne et théorème de Schwarz"
---

# QCM 3 : Calcul différentiel, jacobienne et théorème de Schwarz

### Question 1
Soit `f : ℝ² → ℝ³` une application différentiable. Quelles sont les dimensions de sa matrice jacobienne `J_f(x, y)` ?

1. `2 × 3` (2 lignes, 3 colonnes)
2. `3 × 2` (3 lignes, 2 colonnes)
3. `3 × 3`
4. `2 × 2`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`3 × 2`).**  
Pour une application `f : ℝⁿ → ℝᵖ`, la matrice jacobienne `J_f(a)` comporte `p` lignes (une par composante `fᵢ`) et `n` colonnes (une par variable `xⱼ`). Ici `n = 2` et `p = 3`, donc `J_f(x, y)` est de taille `3 × 2`.

</details>

---

### Question 2
Soit `f(x, y) = (x² + y, x² - y², 1)` de `ℝ²` dans `ℝ³`. Quelle est la matrice jacobienne `J_f(x, y)` ?

1. `[[2x, 1], [2x, -2y], [0, 0]]`
2. `[[2x, 2x, 0], [1, -2y, 0]]`
3. `[[2x, 0], [2x, -2y], [1, 1]]`
4. `[[x², y], [x², -y²], [0, 0]]`

<details>
<summary>Voir la réponse</summary>

**Réponse : 1 (`[[2x, 1], [2x, -2y], [0, 0]]`).**  
Les lignes sont les gradients des trois composantes : `∇(x² + y) = (2x, 1)`, `∇(x² - y²) = (2x, -2y)` et `∇(1) = (0, 0)`.

</details>

---

### Question 3
Si `g : ℝ² → ℝ²` est différentiable en `a` et `f : ℝ² → ℝ³` est différentiable en `g(a)`, quelle formule donne la matrice jacobienne de la composée `f ∘ g` au point `a` ?

1. `J_(f∘g)(a) = J_g(a) · J_f(g(a))`
2. `J_(f∘g)(a) = J_f(g(a)) · J_g(a)`
3. `J_(f∘g)(a) = J_f(a) · J_g(a)`
4. `J_(f∘g)(a) = J_f(g(a)) + J_g(a)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`J_(f∘g)(a) = J_f(g(a)) · J_g(a)`).**  
Par la règle de la chaîne, `d(f ∘ g)_a = df_(g(a)) ∘ dg_a`, ce qui se traduit matriciellement par le produit `J_f(g(a)) · J_g(a)` (de taille `(3 × 2) · (2 × 2) = 3 × 2`).

</details>

---

### Question 4
Soit `f : U ⊂ ℝⁿ → ℝ` une fonction définie sur un ouvert `U` et `a ∈ U`. Parmi les implications suivantes, laquelle est toujours vraie ?

1. `f` admet toutes ses dérivées partielles en `a` ⇒ `f` est continue en `a`
2. `f` est continue en `a` ⇒ `f` est différentiable en `a`
3. `f` est de classe `C¹` sur `U` ⇒ `f` est différentiable en tout point de `U`
4. `f` est différentiable en `a` ⇒ `f` est de classe `C¹` au voisinage de `a`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`C¹` ⇒ différentiable).**  
Si toutes les dérivées partielles de `f` existent et sont continues sur `U`, alors `f` est différentiable sur `U` (et donc continue). Les réciproques sont fausses, et l'existence seule des dérivées partielles en `a` n'implique même pas la continuité en `a`.

</details>

---

### Question 5
Si `f : ℝⁿ → ℝ` est différentiable au point `a`, comment s'exprime sa dérivée directionnelle `D_v f(a)` suivant un vecteur `v ∈ ℝⁿ` ?

1. `D_v f(a) = ‖∇f(a)‖ · ‖v‖`
2. `D_v f(a) = ⟨∇f(a), v⟩`
3. `D_v f(a) = ∇f(a) + v`
4. `D_v f(a) = f(a + v) - f(a)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`D_v f(a) = ⟨∇f(a), v⟩`).**  
Lorsque `f` est différentiable en `a`, `D_v f(a) = df_a(v) = ∑ (∂f/∂xᵢ)(a) · vᵢ = ⟨∇f(a), v⟩`. La direction de plus forte croissance unitaire est celle de `∇f(a) / ‖∇f(a)‖`.

</details>

---

### Question 6
Soit `F : ℝ³ → ℝ` une fonction de classe `C¹` et `S = {x ∈ ℝ³ : F(x) = c}` une surface de niveau. En un point `a ∈ S` où `∇F(a) ≠ 0`, quelle est la position géométrique du vecteur `∇F(a)` par rapport à `S` ?

1. Il est tangent à `S` en `a`
2. Il est orthogonal au plan tangent à `S` en `a`
3. Il est toujours colinéaire au vecteur `a`
4. Il est nul en tout point de `S`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (Il est orthogonal au plan tangent à `S` en `a`).**  
Pour toute courbe `γ(t)` tracée sur `S` passant par `γ(0) = a`, `F(γ(t)) = c` est constante. En dérivant en `t = 0`, on obtient `⟨∇F(a), γ'(0)⟩ = 0`, donc `∇F(a)` est orthogonal à tout vecteur tangent `γ'(0)`.

</details>

---

### Question 7
Que garantit le théorème de Schwarz pour une fonction `f : U ⊂ ℝ² → ℝ` ?

1. Si `f` est de classe `C¹` sur `U`, alors `∂f/∂x = ∂f/∂y`
2. Si `f` est de classe `C²` sur `U`, alors `∂²f/(∂x∂y) = ∂²f/(∂y∂x)` en tout point de `U`
3. Si `∂²f/(∂x∂y)` et `∂²f/(∂y∂x)` existent en `a`, alors elles sont toujours égales
4. Si `f` est continue, sa matrice hessienne est symétrique

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (Si `f` est `C²` sur `U`, alors `∂²f/(∂x∂y) = ∂²f/(∂y∂x)`).**  
La continuité des dérivées secondes croisées assure l'égalité `∂²f/(∂x∂y) = ∂²f/(∂y∂x)`, ce qui rend la matrice hessienne symétrique. Sans l'hypothèse de continuité, l'égalité peut être fausse.

</details>

---

### Question 8
On considère le contre-exemple classique de TD3 : `f(x, y) = x y (x² - y²) / (x² + y²)` si `(x, y) ≠ (0, 0)` et `f(0, 0) = 0`. Que valent `(∂²f/∂x∂y)(0, 0)` et `(∂²f/∂y∂x)(0, 0)` ?

1. Toutes deux valent `0`
2. Toutes deux valent `1`
3. Elles valent respectivement `-1` et `+1` (elles diffèrent)
4. Elles n'existent pas en `(0, 0)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (Elles valent respectivement `-1` et `+1`).**  
On trouve `(∂f/∂x)(0, y) = -y` et `(∂f/∂y)(x, 0) = x`. En dérivant en `0`, `(∂²f/∂y∂x)(0, 0) = -1` et `(∂²f/∂x∂y)(0, 0) = +1` (selon la convention d'ordre, l'une vaut `+1` et l'autre `-1`). Ce contre-exemple montre que `f` n'est pas `C²` en `(0, 0)`.

</details>

---

### Question 9
Soit `f(x, y) = x²y + sin(xy)`. Que vaut la dérivée partielle croisée `(∂²f/∂x∂y)(x, y)` ?

1. `2x + cos(xy)`
2. `2x + cos(xy) - xy sin(xy)`
3. `2y + cos(xy) - xy sin(xy)`
4. `2x - xy sin(xy)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`2x + cos(xy) - xy sin(xy)`).**  
D'abord `∂f/∂x = 2xy + y cos(xy)`. Ensuite on dérive par rapport à `y` : `∂/∂y (2xy + y cos(xy)) = 2x + cos(xy) - xy sin(xy)`.

</details>

---

### Question 10
Soit `f(x, y) = (cos x + sin y, -sin x + cos y, 2 sin x cos y)` et `g(u, v, w) = u² + v² + w`. En simplifiant `g ∘ f`, que vaut la matrice jacobienne `J_(g∘f)(x, y)` ?

1. `(2 cos x, 2 sin y)`
2. `(-2 sin x sin y, 2 cos x cos y)`
3. `(0, 0)`
4. `(-2 sin x, 2 cos y)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`(-2 sin x sin y, 2 cos x cos y)`).**  
En développant, `u² + v² = (cos² x + sin² x) + (sin² y + cos² y) + 2 cos x sin y - 2 sin x cos y = 2 + 2 cos x sin y - 2 sin x cos y`. En ajoutant `w = 2 sin x cos y`, on obtient `(g ∘ f)(x, y) = 2 + 2 cos x sin y`, d'où `∂(g ∘ f)/∂x = -2 sin x sin y` et `∂(g ∘ f)/∂y = 2 cos x cos y`.

</details>
