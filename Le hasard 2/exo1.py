from random import randint

def le_joueur_A_gagne():
    nombre_de_lancers = 0

    while nombre_de_lancers < 4:
        D = randint(1, 6)
        nombre_de_lancers += 1

        if D == 6:
            return "La banque a gagné."

    return "Le joueur A a gagné."

print(le_joueur_A_gagne())