from random import randint

def de_urne():
    de = randint(1, 6)

    if de == 6:
        boule = randint(1, 10)
    else:
        boule = randint(1, 20)

    return de, boule


de, boule = de_urne()
print("Dé :", de)
print("Boule :", boule)

if boule == 1:
    print("Tu as gagné !")
else:
    print("Tu as perdu.")