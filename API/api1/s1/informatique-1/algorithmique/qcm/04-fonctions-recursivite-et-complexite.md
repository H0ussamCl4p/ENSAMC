---
title: "QCM 4 — Fonctions, récursivité et complexité"
---

# QCM 4 — Fonctions, récursivité et complexité

10 questions basées sur le cours Fonctions, la Séance 6 (Tris) et la Séance 7 (Complexité).

---

### Question 1
Quelle est la différence principale entre une **fonction** et une **procédure** en algorithmique ?

1. Une procédure ne peut pas prendre de paramètres
2. Une fonction retourne une valeur, tandis qu'une procédure effectue un traitement sans retourner de valeur
3. Une fonction ne peut pas contenir de boucle
4. Une procédure s'exécute toujours plus vite

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
En C, une procédure correspond à une fonction de type de retour `void`.

</details>

---

### Question 2
Avec un **passage par valeur**, si la fonction modifie son paramètre formel `x`, qu'arrive-t-il à la variable passée en argument dans l'appelant ?

1. Elle est modifiée aussi
2. Elle est remise à `0`
3. Elle reste **inchangée**, car la fonction travaille sur une copie
4. Le programme plante

<details>
<summary>Voir la réponse</summary>

**Réponse : 3.**  
En passage par valeur, seule une copie est transmise. Pour modifier la variable de l'appelant, il faut un passage par variable / référence (en C : passer son adresse `&var` via un pointeur).

</details>

---

### Question 3
Que manque-t-il obligatoirement à une fonction récursive pour ne pas provoquer un débordement de pile (récursion infinie) ?

1. Une boucle `Pour`
2. Un **cas de base** (condition d'arrêt) atteint après un nombre fini d'appels
3. Une variable globale
4. Un tableau

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
Sans cas de base (ou si l'appel récursif ne converge pas vers le cas de base), les appels s'empilent indéfiniment jusqu'au *stack overflow*.

</details>

---

### Question 4
Que retourne `f(4)` pour la fonction récursive suivante ?

```text
Fonction f(n : Entier) : Entier
Début
    Si n <= 1 Alors
        Retourner 1
    Sinon
        Retourner n * f(n - 1)
    FinSi
Fin
```

1. `10`
2. `24`
3. `16`
4. `4`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`24`).**  
C'est la fonction factorielle : `4 * 3 * 2 * 1 = 24`.

</details>

---

### Question 5
Que retourne `longueur(4829)` pour la fonction récursive suivante (Contrôle C 2014–2015, Exercice 2) ?

```text
Fonction longueur(n : Entier) : Entier
Début
    Si n < 10 Alors
        Retourner 1
    Sinon
        Retourner 1 + longueur(n DIV 10)
    FinSi
Fin
```

1. `3`
2. `4`
3. `5`
4. `23`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`4`).**  
`longueur(4829) = 1 + longueur(482) = 2 + longueur(48) = 3 + longueur(4) = 3 + 1 = 4` (nombre de chiffres de `n`).

</details>

---

### Question 6
Quelle est la complexité temporelle dans le pire cas de la **recherche dichotomique** dans un tableau trié de taille `n` ?

1. `O(1)`
2. `O(log n)`
3. `O(n)`
4. `O(n log n)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`O(log n)`).**  
À chaque itération, la taille de la zone de recherche est divisée par 2, donc il faut au plus `⌊log₂(n)⌋ + 1` comparaisons.

</details>

---

### Question 7
Quelle est la complexité temporelle dans le pire cas du **tri par sélection**, du **tri par insertion** et du **tri à bulles** ?

1. `O(n)`
2. `O(n log n)`
3. `O(n²)`
4. `O(2^n)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`O(n²)`).**  
Ces trois tris élémentaires reposent sur deux boucles imbriquées, effectuant environ `n(n - 1) / 2` comparaisons dans le pire cas.

</details>

---

### Question 8
Lequel de ces tris a une complexité de `O(n)` (linéaire) lorsque le tableau est **déjà trié** ?

1. Tri par sélection
2. Tri par insertion
3. Aucun tri ne peut être en `O(n)`
4. Tri par sélection uniquement sur les entiers

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (Tri par insertion).**  
Dans le tri par insertion, si le tableau est déjà trié, chaque élément est immédiatement à sa place (1 seule comparaison par élément, aucun décalage) → `O(n)`. Le tri par sélection reste toujours en `O(n²)`.

</details>

---

### Question 9
Quelle est la complexité de cet extrait en fonction de `n` ?

```text
Pour i de 1 à n Faire
    Pour j de 1 à 10 Faire
        S <- S + 1
    FinPour
FinPour
```

1. `O(1)`
2. `O(n)`
3. `O(n²)`
4. `O(10^n)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`O(n)`).**  
La boucle interne effectue un nombre **constant** d'itérations (`10`), donc le coût total est `10n = O(n)`.

</details>

---

### Question 10
Classe ces complexités de la **plus rapide** (meilleure) à la **plus lente** pour `n` grand :

1. `O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2^n)`
2. `O(1) < O(n) < O(log n) < O(n²) < O(n log n) < O(2^n)`
3. `O(log n) < O(1) < O(n) < O(n²) < O(n log n) < O(2^n)`
4. `O(1) < O(log n) < O(n²) < O(n) < O(n log n) < O(2^n)`

<details>
<summary>Voir la réponse</summary>

**Réponse : 1.**  
L'ordre de croissance asymptotique est toujours : constante < logarithmique < linéaire < quasi-linéaire < quadratique < exponentielle.

</details>
