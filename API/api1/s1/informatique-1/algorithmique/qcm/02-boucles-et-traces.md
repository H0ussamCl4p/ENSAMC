---
title: "QCM 2 — Boucles et traces d'algorithmes"
---

# QCM 2 — Boucles et traces d'algorithmes

10 questions basées sur les TD1/TD2 et les contrôles d'algorithmique (dont le contrôle 1 2019–2020).

---

### Question 1
Que fait l'algorithme `mystere` (Contrôle 1 Algorithmique 2019–2020) pour `N = 123` ?

```text
I <- N
S <- 0
TantQue (I <> 0) Faire
    Q <- I MOD 10
    S <- S * 10 + Q
    I <- I DIV 10
FinTantQue
Afficher(S)
```

1. Affiche `6` (somme des chiffres)
2. Affiche `321` (miroir / inversion des chiffres de `N`)
3. Affiche `123`
4. Boucle infinie

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`321`).**  
Trace pour `N = 123` :
- Itération 1 : `Q = 3`, `S = 3`, `I = 12`
- Itération 2 : `Q = 2`, `S = 32`, `I = 1`
- Itération 3 : `Q = 1`, `S = 321`, `I = 0` → arrêt.

</details>

---

### Question 2
Quelle est la différence fondamentale entre `TantQue` et `Répéter ... Jusqu'à` ?

1. `TantQue` s'exécute au moins une fois, pas `Répéter`
2. `Répéter ... Jusqu'à` exécute le bloc au moins une fois et teste la condition d'arrêt à la fin
3. `TantQue` ne peut pas utiliser de compteur
4. Il n'y a aucune différence

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
Dans `TantQue`, la condition est testée *avant* d'entrer (0 itération possible). Dans `Répéter ... Jusqu'à`, le corps est exécuté au moins une fois et la boucle s'arrête dès que la condition devient vraie.

</details>

---

### Question 3
Combien de fois s'exécute le corps de cette boucle ?

```text
Pour i de 1 à 10 pas 2 Faire
    Afficher(i)
FinPour
```

1. `10` fois
2. `5` fois
3. `6` fois
4. `4` fois

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`5` fois).**  
`i` prend les valeurs `1, 3, 5, 7, 9`, soit 5 itérations (`11 > 10` arrête la boucle).

</details>

---

### Question 4
Que vaut `S` à la fin de cet algorithme ?

```text
S <- 0
Pour i de 1 à 4 Faire
    S <- S + i * i
FinPour
```

1. `10`
2. `20`
3. `30`
4. `16`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`30`).**  
`S = 1² + 2² + 3² + 4² = 1 + 4 + 9 + 16 = 30`.

</details>

---

### Question 5
Dans quel cas l'extrait suivant provoque-t-il une boucle infinie ?

```text
i <- 1
TantQue i <> 10 Faire
    i <- i + 2
FinTantQue
```

1. Jamais, `i` atteint `10`
2. Toujours, car `i` reste impair et saute par-dessus `10` (`9 -> 11`)
3. Seulement si `i` est négatif
4. À cause de l'initialisation `i <- 1` uniquement

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
`i` prend les valeurs `1, 3, 5, 7, 9, 11, ...` : la condition `i <> 10` reste toujours vraie. Il faut écrire `i <= 10` ou `i < 10`.

</details>

---

### Question 6
Pour vérifier qu'un entier `n > 1` est **parfait** (égal à la somme de ses diviseurs propres, Contrôle 1 2019–2020), jusqu'où suffit-il de faire varier le diviseur candidat `d` ?

1. De `1` à `n` inclus
2. De `1` à `n DIV 2` inclus
3. De `2` à `n - 1` inclus
4. De `1` à `n - 2` inclus

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`1` à `n DIV 2`).**  
Aucun diviseur propre de `n` (autre que `n` lui-même) ne peut dépasser `n / 2`. De plus, `1` est toujours un diviseur propre (ne pas l'oublier !).

</details>

---

### Question 7
Pour calculer le PGCD de deux entiers strictement positifs `a` et `b` par l'algorithme d'Euclide :

```text
TantQue b <> 0 Faire
    r <- a MOD b
    a <- b
    b <- r
FinTantQue
```

Où se trouve le PGCD à la sortie de la boucle ?

1. Dans `b`
2. Dans `r`
3. Dans `a`
4. Dans `a + b`

<details>
<summary>Voir la réponse</summary>

**Réponse : 3 (`a`).**  
La boucle s'arrête quand `b = 0` (et `r = 0`). Le dernier reste non nul a été recopié dans `a`.

</details>

---

### Question 8
Pour convertir un entier décimal `n > 0` en binaire (TD2), dans quel ordre obtient-on les bits en faisant `n MOD 2` puis `n <- n DIV 2` ?

1. Du bit de poids fort au bit de poids faible
2. Du bit de poids faible au bit de poids fort (il faut donc les lire à l'envers)
3. Dans un ordre aléatoire
4. Uniquement pour les nombres pairs

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
Les divisions successives par 2 donnent d'abord le bit de poids faible (à droite). Pour afficher le résultat dans le bon sens, on les stocke dans un tableau puis on affiche du dernier au premier.

</details>

---

### Question 9
Combien d'étoiles `*` affiche cette double boucle ?

```text
Pour i de 1 à 4 Faire
    Pour j de 1 à i Faire
        Afficher("*")
    FinPour
FinPour
```

1. `16`
2. `10`
3. `8`
4. `12`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2 (`10`).**  
`1 + 2 + 3 + 4 = 10` étoiles (triangle de hauteur 4).

</details>

---

### Question 10
Quelle structure de boucle est la plus adaptée pour contrôler une saisie utilisateur (redemander `n` tant que `n <= 0`) ?

1. `Pour i de 1 à n`
2. `Répéter Lire(n) Jusqu'à (n > 0)`
3. `Si n <= 0 Alors Lire(n)`
4. `Selon n`

<details>
<summary>Voir la réponse</summary>

**Réponse : 2.**  
On doit lire `n` au moins une fois avant de tester sa validité : `Répéter ... Jusqu'à` est exactement conçu pour la validation de saisie.

</details>
