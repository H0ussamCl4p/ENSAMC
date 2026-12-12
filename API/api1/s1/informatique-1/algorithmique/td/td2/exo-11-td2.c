ALGORITHME : Exo_11_V_SsTableau
r,d,n,m:ENTIER
DEBUT
	FAIRE
		AFFICHER("donner un nombre entier naturel")
		LIRE(m)
	TANTQUE(m<0)
	d<-1
	n<-m
	SI(n=0)ALORS
		AFFICHER(n)
	SINON
		TANTQUE(n!=0)
			r <- n%2
			n <- n/2
			d <- d * 10 + r 
		FINTANTQUE
		//affichage de du nombre d inversement
		TANTQUE(d>=10)
			r <- d%10
			d <- d/10
			AFFICHER(r)
		FINTANTQUE
	FINSI
FIN

//Preuve algorithme 
n<-28
d<-10
> r =0, n=14 , d= 10
> r = 0, n=7 , d= 100 
> r =1, n=3 , d= 1001
> r =1, n=1 , d= 10011
> r =1, n=0 , d= 100111
Arrêt boucle  ====> 00111   != 11100
d= 100111
> r = 1, d= 10011, ====> 1
> r = 1, d= 1001, ====> 1
> r = 1, d= 100, ====> 1
> r = 0, d= 10, ====> 0
> r = 0, d= 1, ====> 0
=====> 11100