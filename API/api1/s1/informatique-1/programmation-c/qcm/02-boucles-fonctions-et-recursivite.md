---
title: "QCM 2 — Boucles, fonctions et récursivité"
---

# QCM 2 — Boucles, fonctions et récursivité

10 questions basées sur la séance 2, les TP2–TP3 et le contrôle QCM C 2016–2017.

---

### Question 1
Si le nombre d'itérations est connu à l'avance, quelle boucle est la plus adaptée (Examen QCM C 2016) ?

1. `while`
2. `do ... while`
3. `for`
4. `switch`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`for`).**  
`for (init; cond; incr)` regroupe l'initialisation, la condition d'arrêt et le pas d'incrémentation en une seule ligne claire.

</details>

---

### Question 2
Qu'affiche le programme suivant (Contrôle C 2016–2017, Question 8) ?

```c
#include <stdio.h>
void trio(int a, int b, int c) {
    a = b + c;
    b = c + a;
    c = a + b;
}
int main(void) {
    int a = 1, b = 2, c = 3;
    trio(a, b, c);
    printf("%d %d %d\n", a, b, c);
    return 0;
}
```

1. `5 8 13`
2. `5 4 3`
3. `1 2 3`
4. `3 6 9`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`1 2 3`).**  
En C, les paramètres simples sont passés **par valeur** : `trio` ne modifie que ses copies locales. Les variables `a, b, c` de `main` restent intactes.

</details>

---

### Question 3
Même exercice avec passage par **adresse** (Contrôle C 2016–2017, Question 9) — qu'affiche ce programme ?

```c
#include <stdio.h>
void trio(int *a, int *b, int *c) {
    *a = *b + *c;
    *b = *c + *a;
    *c = *a + *b;
}
int main(void) {
    int a = 1, b = 2, c = 3;
    trio(&a, &b, &c);
    printf("%d %d %d\n", a, b, c);
    return 0;
}
```

1. `1 2 3`
2. `5 8 13`
3. `5 4 3`
4. `3 6 9`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`5 8 13`).**  
Trace :
- `*a = 2 + 3 = 5`
- `*b = 3 + 5 = 8` (car `*a` vaut déjà `5`)
- `*c = 5 + 8 = 13` (car `*b` vaut déjà `8`).

</details>

---

### Question 4
Que fait l'instruction `continue;` à l'intérieur d'une boucle `for` ?

1. Quitte définitivement la boucle
2. Quitte la fonction `main`
3. Passe directement à l'itération suivante (en exécutant l'incrémentation du `for`)
4. Redémarre la boucle depuis `0`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3.**  
`break` sort complètement de la boucle, alors que `continue` saute le reste du corps de l'itération courante et passe à la suivante.

</details>

---

### Question 5
Qu'affiche ce code ?

```c
int i = 0;
for (i = 0; i < 5; i++) {
    if (i == 3) break;
    printf("%d ", i);
}
```

1. `0 1 2 3 4`
2. `0 1 2 4`
3. `0 1 2`
4. `0 1 2 3`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`0 1 2`).**  
Dès que `i == 3`, `break` interrompt la boucle avant le `printf`.

</details>

---

### Question 6
Combien de fois s'exécute le corps de cette boucle `do ... while` ?

```c
int x = 10;
do {
    printf("%d\n", x);
    x++;
} while (x < 5);
```

1. `0` fois
2. `1` fois (affiche `10`)
3. `5` fois
4. Boucle infinie

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`1` fois).**  
`do ... while` teste la condition **après** avoir exécuté le corps : même si `10 < 5` est faux dès le départ, le bloc s'exécute une fois.

</details>

---

### Question 7
Que retourne `puiss(2, 5)` avec la fonction récursive suivante ?

```c
int puiss(int a, int n) {
    if (n == 0) return 1;
    return a * puiss(a, n - 1);
}
```

1. `10`
2. `16`
3. `32`
4. `25`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`32`).**  
`2 * 2 * 2 * 2 * 2 * 1 = 2⁵ = 32`.

</details>

---

### Question 8
À quoi sert un **prototype de fonction** placé avant `main()` ?

1. Exécuter la fonction avant `main()`
2. Indiquer au compilateur le nom, le type de retour et les types des paramètres d'une fonction définie plus bas dans le fichier
3. Allouer de la mémoire dynamique
4. Rendre toutes les variables globales

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
Le compilateur lit le fichier de haut en bas : le prototype lui permet de vérifier les appels dans `main()` même si le corps de la fonction est écrit après `main()`.

</details>

---

### Question 9
Qu'affiche ce programme utilisant une variable `static` ?

```c
void f(void) {
    static int c = 0;
    c++;
    printf("%d ", c);
}
int main(void) {
    f(); f(); f();
    return 0;
}
```

1. `1 1 1`
2. `1 2 3`
3. `0 1 2`
4. Ne compile pas

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`1 2 3`).**  
Une variable locale `static` n'est initialisée qu'une seule fois et conserve sa valeur entre deux appels successifs de la fonction.

</details>

---

### Question 10
Quel est le piège dans cette boucle ?

```c
int i = 0;
while (i < 3);
{
    printf("%d ", i);
    i++;
}
```

1. Affiche `0 1 2`
2. Boucle infinie à cause du point-virgule `;` juste après `while (i < 3)`
3. Affiche `3`
4. Erreur de compilation

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (Boucle infinie).**  
Le `;` juste après `while (i < 3)` crée une boucle à corps vide : `i` reste à `0` pour toujours et le bloc `{ ... }` n'est jamais atteint.

</details>
