---
title: "QCM 1 — Bases, variables et conditions"
---

# QCM 1 — Bases, variables et conditions

10 questions basées sur le cours d'algorithmique, le TD1 et les contrôles continus. Clique sur **Voir la réponse** après avoir réfléchi.

---

### Question 1
Quelle est la valeur de `x` après l'exécution de ces instructions ?

```text
a <- 5
b <- 2
x <- a DIV b
```

1. `2.5`
2. `2`
3. `1`
4. `3`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`2`).**  
L'opérateur `DIV` désigne la division entière : `5 DIV 2 = 2` (le reste `1` est donné par `MOD`).

</details>

---

### Question 2
Que vaut l'expression `17 MOD 5` ?

1. `3`
2. `2`
3. `3.4`
4. `5`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`2`).**  
`17 = 5 * 3 + 2`, donc le reste de la division euclidienne de `17` par `5` est `2`.

</details>

---

### Question 3
Quelles sont les valeurs finales de `a` et `b` après ces trois instructions ?

```text
a <- 4
b <- 9
a <- b
b <- a
```

1. `a = 9`, `b = 4`
2. `a = 4`, `b = 9`
3. `a = 9`, `b = 9`
4. `a = 4`, `b = 4`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`a = 9`, `b = 9`).**  
`a <- b` écrase la valeur initiale de `a` (`4`). Pour permuter deux variables, il faut passer par une variable temporaire `tmp`.

</details>

---

### Question 4
Soit `a = 3`, `b = 5`, `c = 2`. Quelle est la valeur de l'expression booléenne :
`(a < b) ET NON(b < c)` ?

1. `VRAI`
2. `FAUX`
3. Erreur de type
4. Indéterminée

<details>
<summary>Voir la réponse</summary>

**Réponse : 1 (`VRAI`).**  
`a < b` est `VRAI` (`3 < 5`), `b < c` est `FAUX` (`5 < 2`), donc `NON(FAUX)` est `VRAI`, et `VRAI ET VRAI = VRAI`.

</details>

---

### Question 5
Pour tester si une année `A` est bissextile (TD1 / exercices de base), quelle condition est exacte ?

1. `(A MOD 4 = 0)`
2. `(A MOD 4 = 0) ET (A MOD 100 <> 0)`
3. `((A MOD 4 = 0) ET (A MOD 100 <> 0)) OU (A MOD 400 = 0)`
4. `(A MOD 4 = 0) OU (A MOD 400 = 0)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3.**  
Une année est bissextile si elle est divisible par 4 sans être divisible par 100, **ou** si elle est divisible par 400 (ainsi 1900 n'est pas bissextile, mais 2000 l'est).

</details>

---

### Question 6
Que vaut `res` à la fin de cet extrait si `n = 12` ?

```text
Si n MOD 2 = 0 Alors
    Si n MOD 3 = 0 Alors
        res <- 1
    Sinon
        res <- 2
    FinSi
Sinon
    res <- 3
FinSi
```

1. `1`
2. `2`
3. `3`
4. `res` n'est pas initialisée

<details>
<summary>Voir la réponse</summary>

**Réponse : 1 (`1`).**  
`12` est pair (`12 MOD 2 = 0`) et multiple de 3 (`12 MOD 3 = 0`), donc on entre dans les deux branches `Alors`.

</details>

---

### Question 7
Quelle est la négation logique (loi de De Morgan) de `(x >= 0) ET (x <= 10)` ?

1. `(x < 0) ET (x > 10)`
2. `(x < 0) OU (x > 10)`
3. `(x <= 0) OU (x >= 10)`
4. `(x <> 0) OU (x <> 10)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`(x < 0) OU (x > 10)`).**  
`NON(P ET Q) = (NON P) OU (NON Q)`, et la négation de `>=` est `<` (strict), celle de `<=` est `>`.

</details>

---

### Question 8
À quoi sert principalement la structure `Selon ... Faire` (équivalent de `switch` en C) ?

1. Répéter un bloc tant qu'une condition est vraie
2. Remplacer une cascade de `Si ... Sinon Si ...` testant l'égalité d'une même variable sur des valeurs discrètes
3. Parcourir un tableau de réels
4. Déclarer plusieurs variables en même temps

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
`Selon` simplifie les tests d'égalité multiples sur une même expression discrète (entier ou caractère), au lieu d'imbriquer des `Si ... Sinon Si`.

</details>

---

### Question 9
Quel est le résultat de l'algorithme suivant si l'utilisateur saisit `x = 125` ?

```text
c <- x DIV 100
d <- (x MOD 100) DIV 10
u <- x MOD 10
Afficher(c + d + u)
```

1. `125`
2. `8`
3. `521`
4. `15`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`8`).**  
`c = 1`, `d = 2`, `u = 5` : cet algorithme extrait les chiffres des centaines, dizaines et unités puis affiche leur somme `1 + 2 + 5 = 8`.

</details>

---

### Question 10
Parmi les affirmations suivantes sur un algorithme, laquelle est **fausse** ?

1. Un algorithme doit se terminer en un nombre fini d'étapes
2. Un algorithme dépend toujours d'un langage de programmation précis (comme le C)
3. Chaque instruction d'un algorithme doit être non ambiguë
4. Un algorithme peut produire un résultat à partir de données d'entrée

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
Un algorithme est indépendant du langage de programmation : il décrit la logique de résolution avant son implémentation (en C, Python, etc.).

</details>
