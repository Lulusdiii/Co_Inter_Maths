import matplotlib.pyplot as plt

def compte(lettre, texte):
    compteur = 0

    for L in texte.lower():
        if L == lettre.lower():
            compteur = compteur + 1

    return compteur


def frequences(texte):
    lettres = "abcdefghijklmnopqrstuvwxyz"
    resultat = []

    for lettre in lettres:
        frequence = compte(lettre, texte) / len(texte)
        resultat.append(frequence)

    return resultat


texte = input("Entre un texte sans accents : ")

lettres = ["a", "b", "c", "d", "e", "f", "g", "h", "i",
           "j", "k", "l", "m", "n", "o", "p", "q", "r",
           "s", "t", "u", "v", "w", "x", "y", "z"]

X = list(range(26))
Y = frequences(texte)

plt.bar(X, Y, tick_label=lettres)
plt.show()