---
title: "QCM 5 — Algorithmes de tri et complexité"
---

# QCM 5 — Algorithmes de tri et complexité

10 questions basées sur les séances 6 et 7 (Algorithmes de tri et Analyse de la complexité).

---

### Question 1
Quel algorithme de tri compare deux éléments **adjacents** et les échange s'ils ne sont pas dans le bon ordre, faisant « remonter » le plus grand élément en fin de tableau à chaque passage ?

1. Tri par sélection
2. Tri à bulles
3. Tri par insertion
4. Tri par fusion

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (Tri à bulles).**  
À chaque passage, le plus grand élément non encore placé « remonte » jusqu'à sa position finale à droite.

</details>

---

### Question 2
Soit le tableau `int T[5] = {8, 3, 5, 2, 9};`. Après **2 étapes** d'un **tri par insertion** (ordre croissant, en commençant à `i = 1` puis `i = 2`), que contient `T` ?

1. `[2, 3, 5, 8, 9]`
2. `[3, 5, 8, 2, 9]`
3. `[3, 8, 5, 2, 9]`
4. `[2, 3, 8, 5, 9]`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`[3, 5, 8, 2, 9]`).**  
- `i = 1` : on insère `3` devant `8` → `[3, 8, 5, 2, 9]`
- `i = 2` : on insère `5` entre `3` et `8` → `[3, 5, 8, 2, 9]`.

</details>

---

### Question 3
Combien d'échanges (swaps) effectue **au maximum** le tri par sélection sur un tableau de `n` éléments ?

1. `n - 1` échanges (`O(n)`)
2. `n²` échanges (`O(n²)`)
3. `log n` échanges
4. `n * log n` échanges

<details>
<summary>Voir la réponse</summary>

**Réponse : 1 (`n - 1` échanges).**  
Le tri par sélection fait `O(n²)` comparaisons, mais au plus **1 échange par passage**, soit au maximum `n - 1` échanges au total.

</details>

---

### Question 4
Quelle est la complexité temporelle du **tri par fusion** (*Merge Sort*) dans le pire cas ?

1. `O(n)`
2. `O(n log n)`
3. `O(n²)`
4. `O(log n)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`O(n log n)`).**  
Le tri par fusion divise récursivement le tableau en deux (`log n` niveaux) et fusionne les sous-tableaux en `O(n)` à chaque niveau, soit `O(n log n)` dans tous les cas (meilleur, moyen et pire).

</details>

---

### Question 5
Quel est le principal inconvénient du **tri par fusion** par rapport au tri par insertion ou sélection ?

1. Il est plus lent pour de grands tableaux
2. Il nécessite un tableau auxiliaire de taille `O(n)` (complexité spatiale `O(n)`)
3. Il ne fonctionne pas sur les entiers négatifs
4. Il n'est pas stable

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
Contrairement aux tris par sélection/insertion/bulles qui trient **en place** (`O(1)` mémoire supplémentaire), la fusion classique demande un tableau temporaire de taille `n`.

</details>

---

### Question 6
Quelle est la complexité temporelle de cette fonction C ?

```c
int f(int n) {
    int s = 0;
    for (int i = 1; i < n; i *= 2)
        s += i;
    return s;
}
```

1. `O(1)`
2. `O(log n)`
3. `O(n)`
4. `O(n²)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`O(log n)`).**  
`i` est multiplié par `2` à chaque itération (`1, 2, 4, 8, ...`), donc la boucle fait environ `log₂(n)` tours.

</details>

---

### Question 7
Quelle est la complexité de cet extrait ?

```c
for (int i = 0; i < n; i++)
    for (int j = i + 1; j < n; j++)
        if (tab[i] == tab[j]) count++;
```

1. `O(n)`
2. `O(n log n)`
3. `O(n²)`
4. `O(2^n)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`O(n²)`).**  
Le nombre de paires `(i, j)` testées vaut `n(n - 1) / 2`, ce qui est en `O(n²)`.

</details>

---

### Question 8
Comment optimiser le **tri à bulles** pour obtenir `O(n)` dans le meilleur cas (tableau déjà trié) ?

1. Utiliser un `double` au lieu d'un `int`
2. Utiliser un drapeau booléen `echange` et arrêter l'algorithme dès qu'un passage complet n'effectue aucun échange
3. Parcourir le tableau à l'envers
4. C'est impossible

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
Si aucun échange n'a lieu pendant un passage, le tableau est déjà trié : on sort immédiatement après `n - 1` comparaisons (`O(n)`).

</details>

---

### Question 9
Que signifie qu'un algorithme de tri est **stable** ?

1. Son temps d'exécution ne varie jamais
2. Il préserve l'ordre relatif initial des éléments ayant des clés égales
3. Il ne provoque jamais de segfault
4. Il trie uniquement en ordre croissant

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
Par exemple, si deux étudiants ont la même note, un tri stable (insertion, bulles, fusion) les garde dans leur ordre d'apparition initial.

</details>

---

### Question 10
Quelle est la complexité de la fonction récursive naïve de Fibonacci :

```c
int fib(int n) {
    if (n <= 1) return n;
    return fib(n - 1) + fib(n - 2);
}
```

1. `O(n)`
2. `O(n²)`
3. `O(2^n)` (exponentielle)
4. `O(log n)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`O(2^n)`).**  
Chaque appel génère deux appels récursifs qui recalculent les mêmes sous-problèmes de nombreuses fois : le temps explose exponentiellement (d'où l'intérêt de la version itérative en `O(n)`).

</details>
