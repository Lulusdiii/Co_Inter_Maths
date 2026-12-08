from random import randint

def le_joueur_A_gagne():
    nombre_de_lancers = 0

    while nombre_de_lancers < 4:
        de = randint(1, 6)
        nombre_de_lancers += 1

        if de == 6:
            return False  # La banque gagne

    return True  # Aucun 6 après quatre lancers : A gagne


def frequence_gain_A(nombre_de_parties):
    gains_A = 0

    for partie in range(nombre_de_parties):
        if le_joueur_A_gagne():
            gains_A += 1

    return gains_A / nombre_de_parties


frequence = frequence_gain_A(5000)
print("Fréquence de gain du joueur A :", frequence)