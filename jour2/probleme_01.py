#Section A
from sympy import *
#Je viens d'importer toute sorte de fonctions utilisable dans sympy
point = 2 +1j
#Vérification
image_fonction = point**3-(4-11j)*(point)**2-(22+30j)*point+(68+54j)
print("Question N°1:")
print(image_fonction == 0)
x =symbols('x')
#Je viens de dire à monn environnement que x est une variable je vais l'utiliser dans une équation
equation = x**3-(4-11*I)*(x)**2-(22+30*I)*x+(68+54*I)
#Résolution de l'équation
solutions = solve(equation,x)
print("\nQuestion N°2")
print("Solutions de l'équation",solutions)
#Je vais maintenant transformer les solutions en solutions complexe utilisables par python sans le I
solutions_complexes=[complex(i) for i in solutions]
#Ensuite je vais passer au triage en utilisant cette condition  Im(zC ) < Im(zB) < Im(zA)
solutions_triees = sorted(solutions_complexes,key=lambda z:z.imag)
za=solutions_triees[2]
zb=solutions_triees[1]
zc=solutions_triees[0]
print("\nQuestion N°3")
print("Affixe de A :",za)
print("Affixe de B :",zb)
print("Affixe de C :",zc)

#Section B
#D'après le support on a zd=zc+vecteur(bc) or le vecteur(bc)=zc-zb donc zd=zc+zc-zb
zd=2*zc-zb
print("Question N°4")
print("Affixe de D :",zd)
#Calcul des distances
AB=abs(zb-za)
BC=abs(zc-zb)
AC=abs(zc-za)
print("\nQuestion N°5")
print("Distance AB :",AB)
print("Distance BC :",BC)
print("Distance AC :",AC)
#Vérification triangle rectangle
Triangle_rectangle = abs(AB**2 + BC**2 -AC**2) < 10**(-9)
print("\nABC est un triangle rectangle :",Triangle_rectangle)
#On me demande de calculer l'aire du quadrilatère 
#Ici je constate que ABCD n'est pas un quadrilatère Je me justifie
#DAns le contexte on a dit que Le point D est l’image de C par la translation de vecteur −−→BC
#Ce qui veut donc dire que les points D ,C et B sont tout justement alignés Par conséquent ABCD ne peut pas être un quadrilatère
#Je ne peux donc pas faire la question N°6 
#FIN# Revise le Jour 3
