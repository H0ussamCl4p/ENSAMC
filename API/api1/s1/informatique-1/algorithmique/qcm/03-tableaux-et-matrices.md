---
title: "QCM 3 — Tableaux et matrices"
---

# QCM 3 — Tableaux et matrices

10 questions basées sur les TD2/TD3 et les examens d'algorithmique (palindrome, fusion, insertion, transposée).

---

### Question 1
Un tableau `T` de taille `N` est indexé de `0` à `N - 1`. Quel est l'indice de son dernier élément ?

1. `N`
2. `N - 1`
3. `N + 1`
4. `0`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`N - 1`).**  
Avec une indexation à partir de `0` (comme en C), les `N` cases ont pour indices `0, 1, ..., N - 1`. Accéder à `T[N]` est un débordement de tableau.

</details>

---

### Question 2
Pour tester si un tableau `T[0..N-1]` est un **palindrome** (symétrique, Contrôle 1 2019–2020), quelle comparaison doit être vraie pour tout `i` de `0` à `(N DIV 2) - 1` ?

1. `T[i] = T[N - i]`
2. `T[i] = T[N - 1 - i]`
3. `T[i] = T[i + 1]`
4. `T[i] = T[N DIV 2]`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`T[i] = T[N - 1 - i]`).**  
Pour `i = 0`, on compare `T[0]` avec le dernier élément `T[N - 1]`. `T[N - i]` déborderait dès `i = 0`.

</details>

---

### Question 3
On veut insérer une valeur `VAL` dans un tableau `T[0..N]` dont les `N` premières cases sont déjà triées par ordre **décroissant** (Examen 2016–2017). Quel décalage faut-il faire pour libérer la position `pos` ?

1. Décaler vers la droite de `pos` jusqu'à `N - 1` (sens croissant)
2. Décaler vers la droite de `N` vers `pos + 1` en sens **décroissant** : `T[i] <- T[i - 1]`
3. Échanger `T[pos]` et `T[N]`
4. Décaler vers la gauche

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
Si on décale vers la droite dans le sens croissant (`T[i+1] <- T[i]`), on écrase les éléments suivants avec `T[pos]`. Il faut impérativement parcourir de la fin vers `pos` (sens décroissant).

</details>

---

### Question 4
Pour rechercher le maximum d'un tableau `T[0..N-1]` pouvant contenir des nombres **négatifs**, comment faut-il initialiser `max` ?

1. `max <- 0`
2. `max <- 1`
3. `max <- T[0]`
4. `max <- N`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`max <- T[0]`).**  
Si tous les éléments du tableau sont négatifs (ex. `-5, -2, -9`), initialiser `max <- 0` donnerait un résultat faux (`0` n'est même pas dans le tableau).

</details>

---

### Question 5
Quelle est la précondition indispensable pour appliquer une **recherche dichotomique** dans un tableau `T` ?

1. `T` doit contenir uniquement des entiers positifs
2. `T` doit être de taille paire
3. `T` doit être **trié**
4. Tous les éléments de `T` doivent être distincts

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`T` doit être trié).**  
La dichotomie élimine la moitié de l'intervalle à chaque étape en comparant `x` à `T[milieu]`, ce qui n'est valide que si `T` est ordonné.

</details>

---

### Question 6
On fusionne deux tableaux triés `A` (taille `N`) et `B` (taille `M`) dans `FUS` (Examens 2013–2014 & 2015–2016) avec trois indices `iA`, `iB`, `iFUS`. Que fait-on lorsque la boucle `TantQue (iA < N) ET (iB < M)` se termine ?

1. On s'arrête, `FUS` est déjà complet
2. On recopie les éléments restants du tableau qui n'est pas encore épuisé dans `FUS`
3. On trie `FUS` avec un tri à bulles
4. On remet `iA` et `iB` à `0`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
Quand l'un des deux tableaux atteint sa fin, l'autre contient encore un ou plusieurs éléments (déjà triés et plus grands) qu'il suffit de recopier à la suite dans `FUS`.

</details>

---

### Question 7
Pour calculer la **transposée en place** d'une matrice carrée `M[0..N-1][0..N-1]`, quelles cases `(i, j)` faut-il échanger avec `(j, i)` ?

1. Toutes les cases `i` de `0` à `N - 1` et `j` de `0` à `N - 1`
2. Uniquement le triangle supérieur (`j` de `i + 1` à `N - 1`)
3. Uniquement la diagonale (`i = j`)
4. Faire `M[i][j] <- M[j][i]` sans variable temporaire

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`j` de `i + 1` à `N - 1`).**  
Si on parcourt toute la matrice, chaque paire `(i, j)` est échangée deux fois et la matrice revient à son état initial ! Et sans variable temporaire, on perd l'une des deux valeurs.

</details>

---

### Question 8
Que calcule cet algorithme sur une matrice carrée `M[0..N-1][0..N-1]` ?

```text
S <- 0
Pour i de 0 à N - 1 Faire
    S <- S + M[i][N - 1 - i]
FinPour
```

1. La somme de la diagonale principale (trace)
2. La somme de la diagonale secondaire (anti-diagonale)
3. La somme de la dernière colonne
4. La somme de tous les éléments

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
Quand `i` va de `0` à `N - 1`, la colonne `N - 1 - i` va de `N - 1` à `0` : c'est la diagonale secondaire.

</details>

---

### Question 9
Combien de comparaisons effectue **au maximum** une recherche linéaire dans un tableau de `N` éléments ?

1. `1`
2. `log2(N)`
3. `N`
4. `N²`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`N`).**  
Dans le pire cas (élément absent ou en dernière position), on compare les `N` éléments du tableau.

</details>

---

### Question 10
Soit `T = [4, 7, 1, 9, 2]`. Après le **premier passage** d'un tri par sélection (ordre croissant), quel est l'état du tableau ?

1. `[4, 1, 7, 2, 9]`
2. `[1, 7, 4, 9, 2]`
3. `[1, 4, 7, 9, 2]`
4. `[1, 2, 4, 7, 9]`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`[1, 7, 4, 9, 2]`).**  
Le tri par sélection cherche le minimum de `T[0..4]` (qui est `1` à l'indice 2) et l'échange avec `T[0]` (`4`), ce qui donne `[1, 7, 4, 9, 2]`.

</details>
