---
title: "QCM 3 — Tableaux, pointeurs et allocation dynamique"
---

# QCM 3 — Tableaux, pointeurs et allocation dynamique

10 questions directement inspirées de la séance 3, des TP4–TP7 et du contrôle QCM C 2016–2017.

---

### Question 1
Que se passe-t-il à l'exécution de ce code (Contrôle C 2016–2017, Question 3) ?

```c
#include <stdio.h>
int main() {
    int i = 0;
    int *ptr;
    *ptr = i;
    printf("%d\n", ++*ptr);
    return 0;
}
```

1. Affiche `0`
2. Affiche `1`
3. Comportement indéfini / erreur de segmentation (pointeur non initialisé)
4. Ne compile pas

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (Erreur de segmentation / comportement indéfini).**  
`ptr` n'a reçu aucune adresse valide (`ptr = &i;` manque). Déréférencer `*ptr = i;` écrit dans une zone mémoire aléatoire !

</details>

---

### Question 2
Qu'affiche le programme suivant (Contrôle C 2016–2017, Question 6) ?

```c
#include <stdio.h>
int main() {
    int a = 5, b = a;
    int *ptr1 = &a, *ptr2 = ptr1;
    b = (*ptr2)++;
    printf("a = %d, b = %d, *ptr1 = %d, *ptr2 = %d\n", a, b, *ptr1, *ptr2);
    return 0;
}
```

1. `a = 5, b = 5, *ptr1 = 5, *ptr2 = 5`
2. `a = 6, b = 5, *ptr1 = 6, *ptr2 = 6`
3. `a = 6, b = 6, *ptr1 = 6, *ptr2 = 6`
4. Ne compile pas

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`a = 6, b = 5, *ptr1 = 6, *ptr2 = 6`).**  
`ptr1` et `ptr2` pointent tous les deux vers `a`. `(*ptr2)++` est une post-incrémentation : `b` reçoit l'ancienne valeur de `a` (`5`), puis `a` passe à `6`.

</details>

---

### Question 3
Qu'affiche ce code (Contrôle C 2016–2017, Question 12) ?

```c
#include <stdio.h>
#define TAB_LENGTH 3
int main() {
    int tab[TAB_LENGTH];
    int *ptr = tab;
    for (int j = 0; j < TAB_LENGTH; j++) tab[j] = 5;
    *(ptr + 1) = 3;
    printf("[%d %d %d]\n", tab[0], tab[1], tab[2]);
    return 0;
}
```

1. `[5 5 5]`
2. `[3 5 5]`
3. `[5 3 5]`
4. Erreur de segmentation

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`[5 3 5]`).**  
`ptr` pointe sur `&tab[0]`, donc `*(ptr + 1)` désigne `tab[1]`.

</details>

---

### Question 4
Quel est le bug dans cette boucle (Contrôle C 2016–2017, Question 11) ?

```c
#define TAB_LENGTH 3
int tab[TAB_LENGTH];
for (int j = 0; j <= TAB_LENGTH; j++)
    tab[j] = 5;
```

1. La boucle ne démarre pas
2. Débordement de tableau : `j` atteint `3` (`tab[3]` hors limites)
3. `tab[0]` n'est pas initialisé
4. Aucun bug

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (Débordement de tableau).**  
Un tableau de taille `3` a pour indices valides `0, 1, 2`. La condition doit être `j < TAB_LENGTH` (strictement inférieur).

</details>

---

### Question 5
Que fait `printf("%p\n", &*ptr);` lorsque `int i; int *ptr = &i;` (Contrôle C 2016–2017, Question 4) ?

1. Ne compile pas
2. Affiche l'adresse de `i` en hexadécimal
3. Affiche l'adresse de `ptr`
4. Erreur à l'exécution

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
`*ptr` est l'objet `i`, et `&(*ptr)` est donc l'adresse de `i` (égale à `ptr`), affichée en hexadécimal par `%p`.

</details>

---

### Question 6
Quelle expression est **strictement équivalente** à `tab[i]` en C ?

1. `*tab + i`
2. `*(tab + i)`
3. `&tab + i`
4. `tab + *i`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`*(tab + i)`).**  
Par définition du langage C, `tab[i]` est du sucre syntaxique pour `*(tab + i)`. Attention : `*tab + i` ajoute `i` à la *valeur* de `tab[0]`.

</details>

---

### Question 7
Pour allouer dynamiquement un tableau de `n` entiers `int` (Contrôle C 2014–2015, Exercice 3), quelle instruction est correcte ?

1. `int *p = malloc(n);`
2. `int *p = (int *)malloc(n * sizeof(int));`
3. `int p[n] = malloc(sizeof(int));`
4. `int *p = free(n * sizeof(int));`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`(int *)malloc(n * sizeof(int))`).**  
`malloc` attend une taille en **octets**. Oublier `* sizeof(int)` alloue `n` octets au lieu de `4 * n` octets (sur une architecture 32/64 bits).

</details>

---

### Question 8
Quelle est la différence entre `malloc` et `calloc` ?

1. `calloc` libère la mémoire automatiquement
2. `calloc` initialise tous les octets alloués à `0`, alors que `malloc` laisse la mémoire non initialisée
3. `malloc` ne fonctionne que pour les `int`
4. Aucune différence

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
`calloc(n, sizeof(int))` alloue `n` éléments et met tous les bits à `0`, tandis que `malloc` laisse les valeurs résiduelles en mémoire.

</details>

---

### Question 9
Que faut-il toujours faire après avoir fini d'utiliser un bloc alloué par `malloc` ou `calloc` ?

1. Appeler `fclose(p);`
2. Appeler `free(p);` pour éviter une fuite mémoire
3. Mettre `p = 0;` sans rien libérer
4. Rien, le C possède un garbage collector

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`free(p);`).**  
Le C n'a pas de ramasse-miettes : toute mémoire allouée sur le tas avec `malloc`/`calloc`/`realloc` doit être libérée avec `free(p)` (et idéalement `p = NULL;` ensuite).

</details>

---

### Question 10
Dans le code suivant, que vaut `*(ptr - 1)` si `int tab[3] = {5, 5, 5}; int *ptr = &tab[3];` (Contrôle C 2016–2017, Question 14) ?

1. `tab[0]`
2. `tab[1]`
3. `tab[2]`
4. Erreur de compilation

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`tab[2]`).**  
En C, pointer « juste après la fin » d'un tableau (`&tab[3]`) est autorisé tant qu'on ne le déréférence pas ; `ptr - 1` pointe alors sur `&tab[2]`.

</details>
