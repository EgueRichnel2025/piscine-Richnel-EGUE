#!/bin/bash
#C'est le shebang il indinque au système quel programme utiliser pour exécuter le code
#Première question Affichage chemin absolu
echo "Chemin absolu dossier actuel"
pwd
#Question 2 Affichage du contenu du dossier avec détails complet
ls -lah
#l c'est pour lister a permet d'afficher les dossiers cachés les détails aussi le h affiche les détails aussi
#Question 3 Création de dossier
if [ -d "ama_piscine" ]; then
   echo "Ce dossier existe déjà...."
else
  echo "Création du dossier....."
  mkdir ama_piscine
fi
#Cette condition vérifie si ama_piscine existe déjà.Si non elle crée le dossier si oui elle dit que le dossier existe

#Question 4 entrer dans le dossier ama_piscine et confirmer la position
cd ama_piscine/ && pwd
#Question 5 Création de trois dossiers
echo "Créations de dossiers......."
mkdir jour1 jour2 jour3
echo "Dossiers crées"
#Créations des fichiers dans jour1
cd jour1/ && touch script.sh notes.txt donnees.csv rapport.md
echo "Fichiers créés"
#Question 7 affichage du contenu
ls -lah
#Questions 8 et 9 
echo "AMA - Piscine Cohorte 2 - Jour 1" > notes.txt
echo "Etudiant : [ Richnel ]" >> notes.txt
echo "Date : [ 1er Juin 2026 ]" >> notes.txt
echo "Statut : En cours" >> notes.txt
#Question 10
cat notes.txt
#Questions 11
head -1 notes.txt
#question 12
tail -1 notes.txt
#question 13
WC -l notes.txt
#Question 14
grep "Statut" notes.txt
#Question 15
cp notes.txt ../jour2/
cp notes.txt ../jour3/
echo "Copie de fichiers terminés"
#Question 16
cd .. && tree
#question 17
mv jour1/donnees.csv jour1/resultats_jour1.csv
#question 18
mv jour1/rapport.md jour2/
#question 19
rm jour1/script.sh
#question 20
ls -lah jour1/
ls -lah jour2/
ls -lah jour3/
#question 21
find . -name "*.txt"
#question 22
find . -name "*notes*"
#Question 23
if which python > /dev/null; then
  python --version
else
  echo "Python n'est pas installé"
  exit 1
fi
#question 24
which python
#question 25
pip list > jour1/librairies.txt

for lib in numpy scipy sympy; do
   if python -c "import $lib" 2>/dev/null; then
     echo " $lib [OK] "
    else
      echo " $lib [MANQUANTE]"
    fi
done

echo "Recapitulatif"
echo ""
echo "Arbre créer"
tree
echo "contenu de notes.txt"
cat jour1/notes.txt
echo ""
echo "Librairies vérifiées"
pip show numpy &> /dev/null && echo "Numpy [OK]" || echo "Numpy [MANQUANTE]"
pip show scipy &> /dev/null && echo "scipy [OK]" || echo "scipy [MANQUANTE]"
pip show sympy &> /dev/null && echo "sympy [OK]" || echo "sympy [MANQUANTE]"