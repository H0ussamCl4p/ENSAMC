ALGORITHLE  Exo5
N : ENTIER
DEBUT
//N <- 0
	AFFICHER("Donner un nombre entier")
	LIRE(N)
	ind <- 0
	FAIRE
		N <- N/10
		ind <- ind + 1
	TANTQUE(N!=0)

	AFFICHER("le nombre ",N," a ", ind, "chiffres")
FIN

ALGORITHLE  Exo7_1
n,i : ENTIER
V,Max: REEL
DEBUT
	FAIRE
		AFFICHER("Donner le nombre de valeurs réel ")
		LIRE(n)
	TANTQUE(n<=0)

	AFFICHER("donner la 1ére valeur")
	LIRE(Max)

	POUR(i<-2,i<=n,i<-i+1)
		AFFICHER("donner la  ",i,"éme valeur")
		LIRE(V)
		SI(Max<V) ALORS
			Max <- v
		FINSI
	FINPOUR
	AFFICHER("le max des valeurs introduites est =",Max)

FIN

ALGORITHLE  Exo7_2 
n,i, ind: ENTIER
V,Max: REEL
DEBUT
	FAIRE
		AFFICHER("Donner le nombre de valeurs réel ")
		LIRE(n)
	TANTQUE(n<=0)

	AFFICHER("donner la 1ére valeur")
	LIRE(Max)
	ind<-1

	POUR(i<-2,i<=n,i<-i+1)
		AFFICHER("donner la  ",i,"éme valeur")
		LIRE(V)
		SI(Max<V) ALORS
			Max <- v
			ind <- i
		FINSI
	FINPOUR
	AFFICHER("le max des valeurs introduites est =",Max,"C’était le nombre numéro ",ind)

FIN



