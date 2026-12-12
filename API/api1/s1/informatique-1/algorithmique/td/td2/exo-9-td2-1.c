ALGORITHME   Exo_9_serie_1
i,S,n: ENTIER
DEBUT
	FAIRE
		AFFICHER("Donner une valeur n")
		LIRE (n)
	TANTQUE(n<1)
	S<-0
	POUR(i<-1,i<=n,i<-i+1)
		S<-S+i*i
	FINPOUR
	AFFICHER("La serie=",S)
FIN