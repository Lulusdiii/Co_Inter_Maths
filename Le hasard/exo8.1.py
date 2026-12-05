from random import randint

de = randint(1, 6)

if de == 6:
    boule = randint(1, 10)
else:
    boule = randint(1, 20)

print("Résultat du dé :", de)
print("Numéro de la boule :", boule)

if boule == 1:
    print("Tu as gagné !")
else:
    print("Tu as perdu.")