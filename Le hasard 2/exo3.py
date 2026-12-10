from random import randint


def simuler_partie():
    nombre_cases_tortue = 0

    while nombre_cases_tortue < 6:
        resultat_de = randint(1, 6)

        if resultat_de == 6:
            return "Le lièvre a gagné."

        nombre_cases_tortue += 1

    return "La tortue a gagné."


gains_lievre = 0
gains_tortue = 0

for partie in range(1000):
    resultat = simuler_partie()

    if resultat == "Le lièvre a gagné.":
        gains_lievre += 1
    else:
        gains_tortue += 1

frequence_lievre = gains_lievre / 1000
frequence_tortue = gains_tortue / 1000

print("Fréquence de victoire du lièvre :", frequence_lievre)
print("Fréquence de victoire de la tortue :", frequence_tortue)

if gains_lievre > gains_tortue:
    print("Le lièvre a gagné le plus de parties.")
elif gains_tortue > gains_lievre:
    print("La tortue a gagné le plus de parties.")
else:
    print("Les deux animaux ont gagné autant de parties.")