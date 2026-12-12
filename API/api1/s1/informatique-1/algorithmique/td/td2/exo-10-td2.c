ALGORITHME Exo_10_1
n,i: ENTIER
DEBUT
	AFFICHER("Entrer un entier")
	LIRE(n)
	SI(n=0) ALORS 
		AFFICHER("Tous les nombres divisent 0")
	SINON
		SI(n<0) ALORS
			m<- -n
		SINON
			m<- n
		FINSI
		POUR(i<-1, i<=m, i<-i+1)
			SI (m%i=0) ALORS
				AFFICHER(i,"est un diviseur de",n)
			FINSI
		FINPOUR
	FINSI
FIN
ALGORITHME Exo_10_2
n,d,i: ENTIER
DEBUT
	FAIRE
		AFFICHER("Entrer un entier")
		LIRE(n)
	TANTQUE (n<0)
	d<-0
	POUR(i<-0, i<=n, i<-i+1)
		SI(i*i=n) ALORS
			AFFICHER(n,"est un carrée parfait")
			d<-1
		FINSI
	FINPOUR

	SI (d=0) ALORS
		AFFICHER(n,"n'est pas un carrée parfait")
	FINSI
FIN
ALGORITHME Exo_10_2_V2
n,d,i: ENTIER
DEBUT
	FAIRE
		AFFICHER("Entrer un entier")
		LIRE(n)
	TANTQUE (n<0)
	d<-0
	POUR(i<-0, i<=n, i<-i+1)
		SI(i*i=n) ALORS
			AFFICHER(n,"est un carrée parfait")
			d<-1
			i<- n+1
		FINSI
	FINPOUR

	SI (d=0) ALORS
		AFFICHER(n,"n'est pas un carrée parfait")
	FINSI
FIN
ALGORITHME Exo_10_2_V3
n,d,i: ENTIER
DEBUT
	FAIRE
		AFFICHER("Entrer un entier")
		LIRE(n)
	TANTQUE (n<0)
	d<-0
	i<-0
	TANTQUE((i*i<=n) ET (d=0))
		SI(i*i=n) ALORS
			AFFICHER(n,"est un carrée parfait")
			d<-1
		FINSI
		i<-i+1
	FINTANTQUE
	SI (d=0) ALORS
		AFFICHER(n,"n'est pas un carrée parfait")
	FINSI
FIN
n<- 16
d=0, i=0
> d=0 , i=1
> d=0 , i=2
> d=0 , i=3
> d=0 , i=4
> d=1 , i=5
	n est un carrée parfait
n<- 17
> d=0 , i=1
> d=0 , i=2
> d=0 , i=3
> d=0 , i=4
> d=0 , i=5
...
> d=0 , i=18
	n n'est pas un carrée parfait

