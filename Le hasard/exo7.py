from random import randint

eleves = []

nombre = int(input("Combien y a-t-il d'élèves ? "))

for i in range(nombre):
    nom = input("Nom de l'élève : ")
    eleves.append(nom)

numero_groupe = 1

while len(eleves) >= 2:
    indice = randint(0, len(eleves) - 1)
    eleve1 = eleves.pop(indice)

    indice = randint(0, len(eleves) - 1)
    eleve2 = eleves.pop(indice)

    print("Groupe", numero_groupe, ":", eleve1, "et", eleve2)
    numero_groupe = numero_groupe + 1

if len(eleves) == 1:
    print(eleves[0], "n'a pas de partenaire.")