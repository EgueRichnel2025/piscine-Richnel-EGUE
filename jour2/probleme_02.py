from scipy.stats import hypergeom
#Je viens tout juste d'importer la loi hypergéométrique ,elle est utilisée lorsque l'on effevtue un tirage sans remise dans une population finie
from math import comb#Je viens tout juste d'importer la fonction comb qui permet de faire la la combinaison

#Recenson les données du support
#Population totale de certifiés
N=200
#Nombre de certifiés ayant trouvé un emploi dans les 3 mois
K=120
#Taille de l'échantillon choisi
n=3
#On a alors N la population totale K le nombre de succès et n le nombre de tirages
loi = hypergeom(N,K,n)

#Probabilité que les 3 certifies choisis aient tous trouvé un emploi dans les 3 mois
#pmf(k) donne P(X=k) et ici k=3
p1= loi.pmf(3)
print("Question N°1")
print("Probabilité que les 3 aient trouvé un emploi : ", round(p1,4))

#Probabilité qu’exactement 1 des 3 certifies n’ait pas encore trouve d’emploi
#Le nombre de personne sans emploi est 
sans_emploi = 30
#Le nombre de personnes avec emploi
avec_emploi = 170
#La formule est donc (C(30,1)*C(170,1) )/ C(200,3)
p2= (comb(sans_emploi,1)*comb(avec_emploi,1)) / comb(200,3)
print("\nQuestion N°2")
print("Probabilité que les 3 aient trouvé un emploi est : ", round(p2,4))

esperance = loi.mean()
variance = loi.var()
print("\nQuestion N°3")
print("Espérance E(X) =", esperance)
print("Variance V(x) = ",variance)

#sf(1) signifie que P(x>1) comme X est un netier on a P(X>1)=P(X>=2)
p4=loi.sf(1)
print("\nQuestion N°4")
print("Probabilite que X ≥ 2 : ",round(p4,4))