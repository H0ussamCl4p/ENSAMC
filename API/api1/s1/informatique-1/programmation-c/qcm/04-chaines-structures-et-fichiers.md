---
title: "QCM 4 — Chaînes, structures et fichiers"
---

# QCM 4 — Chaînes, structures et fichiers

10 questions basées sur la séance 4, les TP6–TP7 et les examens de programmation C (2014–2017).

---

### Question 1
Combien d'octets occupe en mémoire la chaîne littérale `"ENSAM"` ?

1. `5` octets
2. `6` octets (les 5 lettres + le caractère nul `'\0'`)
3. `4` octets
4. `10` octets

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`6` octets).**  
En C, toute chaîne de caractères se termine par le caractère sentinelle `'\0'`. `strlen("ENSAM")` retourne `5`, mais `sizeof("ENSAM")` vaut `6`.

</details>

---

### Question 2
Que retourne `strcmp("abc", "abc")` ?

1. `1`
2. `-1`
3. `0`
4. `VRAI`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`0`).**  
Piège classique ! `strcmp(s1, s2)` retourne `0` quand les deux chaînes sont **égales** (négatif si `s1 < s2`, positif si `s1 > s2`). On écrit donc `if (strcmp(s1, s2) == 0)`.

</details>

---

### Question 3
Peut-on copier une chaîne `s1` dans `char s2[20];` en écrivant `s2 = s1;` ?

1. Oui, directement
2. Non, il faut utiliser `strcpy(s2, s1);` (de `<string.h>`)
3. Oui, seulement si `s1` est plus courte
4. Oui, avec `s2 == s1;`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
En C, un nom de tableau n'est pas modifiable par affectation (`s2 = s1` ne compile pas). On utilise `strcpy(s2, s1)` ou `strncpy`.

</details>

---

### Question 4
Quelle fonction permet d'écrire une sortie formatée **dans une chaîne de caractères** (Contrôle C 2016–2017, Question 15) ?

1. `fprintf`
2. `sprintf`
3. `strcpy`
4. `strpbrk`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`sprintf`).**  
`printf` écrit sur la console, `fprintf` écrit dans un fichier (`FILE*`), et `sprintf` (ou `snprintf`) écrit dans un tampon `char[]`.

</details>

---

### Question 5
Soit la structure (Examen C 2016–2017) :

```c
typedef struct {
    char nom[20];
    int age;
} Contact;
```

Si on déclare `Contact c;` et `Contact *p = &c;`, comment accéder au champ `age` via `p` ?

1. `p.age`
2. `p->age` (ou `(*p).age`)
3. `*p.age`
4. `p[age]`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`p->age`).**  
On utilise `.` sur une structure (`c.age`) et `->` sur un pointeur vers structure (`p->age`). Attention : `*p.age` échoue car `.` est prioritaire sur `*`.

</details>

---

### Question 6
À quoi sert le mot-clé `typedef` devant `struct { ... } Personne;` ?

1. Allouer automatiquement la structure sur le tas
2. Créer un alias de type `Personne` pour ne plus avoir à écrire `struct Personne` à chaque déclaration
3. Rendre les champs constants
4. Initialiser les champs à `0`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
Avec `typedef`, on déclare simplement `Personne p;` au lieu de `struct Personne p;`.

</details>

---

### Question 7
Que fait `fopen("data.txt", "w")` si le fichier `data.txt` existe déjà ?

1. Ajoute à la fin du fichier existant
2. Ouvre en lecture seule
3. **Écrase** (vide) le contenu existant du fichier
4. Retourne toujours `NULL`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (Écrase le contenu).**  
- `"r"` : lecture seule (`NULL` si absent)
- `"w"` : écriture (crée le fichier ou **vide** l'existant)
- `"a"` : ajout en fin de fichier (*append*)

</details>

---

### Question 8
Comment vérifier que l'ouverture d'un fichier `FILE *f = fopen("Contacts.txt", "r");` a réussi ?

1. `if (f == 0)` signifie qu'elle a réussi
2. `if (f != NULL)`
3. `if (f == EOF)`
4. On n'a jamais besoin de vérifier

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`if (f != NULL)`).**  
En cas d'échec (fichier inexistant, permissions), `fopen` retourne `NULL`. Utiliser `f` sans vérifier provoque un crash.

</details>

---

### Question 9
Pourquoi `scanf("%s", nom);` pose-t-il un problème pour lire un nom complet comme `"ALLOUCH ALI"` (Contrôle C 2014–2015) ?

1. `%s` ne lit qu'un seul caractère
2. `%s` s'arrête au premier espace blanc (il ne lira que `"ALLOUCH"`)
3. `%s` n'ajoute pas `'\0'`
4. `%s` ne fonctionne pas sur `char[]`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
`scanf("%s", ...)` s'arrête dès le premier espace, tabulation ou retour à la ligne. Pour lire une ligne contenant des espaces, on utilise `fgets(nom, sizeof(nom), stdin)`.

</details>

---

### Question 10
Quelle fonction ferme proprement un fichier ouvert avec `fopen` et vide les tampons d'écriture ?

1. `free(f);`
2. `close(f);`
3. `fclose(f);`
4. `exit(f);`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`fclose(f);`).**  
`fclose(f)` force l'écriture des données encore en tampon (*flush*) et libère la ressource système associée au flux `FILE*`.

</details>
