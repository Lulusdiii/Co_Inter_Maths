from random import randint

def affichage():
    premier = randint(1, 9)
    deuxieme = randint(0, 9)
    troisieme = randint(0, 9)
    return [premier, deuxieme, troisieme]


def gain(partie):
    a = partie[0]
    b = partie[1]
    c = partie[2]

    if a == b and b == c:
        return 50
    elif b == a + 1 and c == b + 1:
        return 20
    else:
        return 0


def gain_moyen(nombre_parties):
    total = 0

    for i in range(nombre_parties):
        partie = affichage()
        total = total + gain(partie)

    return total / nombre_parties


print("Gain moyen :", gain_moyen(10000))