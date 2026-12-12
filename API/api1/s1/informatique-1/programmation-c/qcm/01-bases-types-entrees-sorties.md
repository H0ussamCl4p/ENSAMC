---
title: "QCM 1 — Bases, types et entrées/sorties"
---

# QCM 1 — Bases, types et entrées/sorties

10 questions inspirées des séances 0–1, des TP1–TP2 et du contrôle QCM C 2016–2017.

---

### Question 1
Qu'affiche le programme suivant (Contrôle C 2016–2017) ?

```c
#include <stdio.h>
int main() {
    int a = 1;
    int b = 2;
    printf("a = %d, b = %d\n", b, a);
    return 0;
}
```

1. Ne compile pas
2. `a = 1, b = 2`
3. `a = 2, b = 1`
4. Erreur à l'exécution

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`a = 2, b = 1`).**  
`printf` remplace les `%d` dans l'ordre des arguments passés (`b` puis `a`), peu importe le texte écrit avant `=`.

</details>

---

### Question 2
Qu'affiche ce programme ?

```c
#include <stdio.h>
int main() {
    int i = 0;
    printf("%d\n", i++);
    return 0;
}
```

1. `0`
2. `1`
3. `2`
4. Ne compile pas

<details>
<summary>Voir la réponse</summary>

**Réponse : 1 (`0`).**  
`i++` est la **post-incrémentation** : elle évalue d'abord la valeur actuelle (`0`), puis incrémente `i` à `1`. Avec `++i`, on afficherait `1`.

</details>

---

### Question 3
Que fait le programme suivant (Contrôle C 2016–2017) ?

```c
#include <stdio.h>
int main() {
    int i = '0';
    printf("%d\n", i);
    return 0;
}
```

1. Ne compile pas
2. Affiche `0`
3. Affiche `48` (code ASCII du caractère `'0'`)
4. Erreur de segmentation

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`48`).**  
En C, un caractère `'0'` est un entier égal à son code ASCII (`48`). L'afficher avec `%d` affiche `48` (et avec `%c` il afficherait `0`).

</details>

---

### Question 4
Qu'affiche ce code ?

```c
#include <stdio.h>
int main() {
    int i, j = 0;
    i = j = 6;
    printf("i = %d, j = %d\n", i, j);
    return 0;
}
```

1. Ne compile pas
2. `i = 0, j = 6`
3. `i = 6, j = 6`
4. `i = 1, j = 6`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`i = 6, j = 6`).**  
L'opérateur d'affectation `=` est associatif à droite et retourne la valeur affectée : `j = 6` vaut `6`, qui est ensuite affecté à `i`.

</details>

---

### Question 5
Quelle est la valeur affichée par :

```c
float x = 5 / 2;
printf("%.1f\n", x);
```

1. `2.5`
2. `2.0`
3. `2`
4. `3.0`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`2.0`).**  
`5` et `2` sont deux `int`, donc `5 / 2` effectue une division entière (`2`), convertie ensuite en `float` (`2.0`). Pour obtenir `2.5`, il faut écrire `5.0 / 2` ou `(float)5 / 2`.

</details>

---

### Question 6
Quelle instruction `scanf` est **correcte** pour lire un entier dans `int n;` ?

1. `scanf("%d", n);`
2. `scanf("%d", &n);`
3. `scanf("%f", &n);`
4. `scanf(&n, "%d");`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`scanf("%d", &n);`).**  
`scanf` a besoin de l'**adresse** de la variable (`&n`) pour y écrire la valeur lue. Oublier `&` provoque un comportement indéfini (souvent une erreur de segmentation).

</details>

---

### Question 7
Quel est le résultat de l'instruction `switch` suivante si `x = 1` (attention aux `break`) ?

```c
switch (x) {
    case 1: printf("A");
    case 2: printf("B"); break;
    default: printf("C");
}
```

1. `A`
2. `AB`
3. `ABC`
4. Ne compile pas

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`AB`).**  
Sans `break` à la fin du `case 1`, l'exécution continue dans le `case 2` (*fall-through*) jusqu'au `break`.

</details>

---

### Question 8
À quoi sert `#include <stdio.h>` au début d'un fichier `.c` ?

1. Compiler plus vite le programme
2. Inclure les déclarations des fonctions d'entrées/sorties standard (`printf`, `scanf`, `fopen`...)
3. Déclarer la fonction `malloc`
4. Définir les fonctions mathématiques (`sqrt`, `pow`)

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
`malloc`/`free` sont dans `<stdlib.h>`, et `sqrt`/`pow` dans `<math.h>`.

</details>

---

### Question 9
Que vaut `(5 == 5) + (3 > 7)` en langage C ?

1. `VRAI`
2. `1`
3. `2`
4. `0`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`1`).**  
En C, une comparaison vraie vaut `1` et une comparaison fausse vaut `0`. Donc `1 + 0 = 1`.

</details>

---

### Question 10
Quelle commande compile `prog.c` avec `gcc` en produisant un exécutable nommé `prog` ?

1. `gcc prog.c -o prog`
2. `gcc -c prog.c prog`
3. `run prog.c`
4. `gcc -o prog.c prog`

<details>
<summary>Voir la réponse</summary>

**Réponse : 1 (`gcc prog.c -o prog`).**  
L'option `-o` indique le nom du fichier exécutable de sortie. Attention à ne jamais mettre le `.c` juste après `-o`, sinon `gcc` écraserait votre code source !

</details>
