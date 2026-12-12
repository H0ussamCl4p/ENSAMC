ALGORITHME exo9_2
n,m,i,j : ENTIER
S1,S2 : REEL
DEBUT
	FAIRE
		AFFICHER("Donner deux entier n et m") 
		LIRE(n,m)
	TANTQUE((n<1)OU(m<0))
	S1<-0
	POUR(i <- 1, i<=n,i<-i+1)
		S2 <- 0
		POUR(j <- 0, j<=m,j<-j+1)
			S2 <- S2+1.0/(i+j)
		FINPOUR
		S1 <- S1 +S2
	FINPOUR
	AFFICHER("la résultat = ",S)

FIN

ALGORITHME exo9_3
n,i,j,k : ENTIER
S1,S2, S3: ENTIER
DEBUT
	//introduction données utilisateur
	FAIRE
		AFFICHER("Donner deux entier n") 
		LIRE(n)
	TANTQUE((n<1))
	//traitement
	S1<-0
	POUR(i <- 1, i<=n,i<-i+1)
		S2 <- 0
		POUR(j <- 0, j<=i,j<-j+1)
			S3 <- 0
			POUR(k <- j, k<=i ,k<-k+1)
				S3 <- S3+ i + j -k
			FINPOUR
			S2<- S2 + S3 +4
		FINPOUR
		S1 <- S1 + S2*2
	FINPOUR
	//affichage de résultat
	AFFICHER("la résultat = ",S1)
FIN

ALGORITHME exo9_4
n,m,i,j : ENTIER
P1,S2 : REEL
DEBUT
	FAIRE
		AFFICHER("Donner deux entier n et m") 
		LIRE(n,m)
	TANTQUE((n<1)OU(m<1))

	P1<-1
	POUR(i <- 1, i<=n,i<-i+1)
		S2 <- 0
		POUR(j <- 1, j<=m,j<-j+1)
			S2 <- S2+(1.0*(i+j))/(i*j)
		FINPOUR
		P1 <- P1*S2
	FINPOUR

	AFFICHER("la résultat = ",P1)
FIN