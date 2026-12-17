"""Chapitre 1 : le neurone artificiel, pièce par pièce (blocs b001 à b013).

Somme pondérée, biais, puis fonction d'activation : seuil, sigmoïde, ReLU.
"""
from neurone import pente_relu, relu, seuil, sigmoide, sous_titre


def porte_et_a_la_main():
    """b001 : trois lignes de calcul, et le neurone répond comme une porte ET."""
    def neurone(x1, x2):
        s = 1.0 * x1 + 1.0 * x2 - 1.5
        return 1 if s > 0 else 0

    for a in (0, 1):
        for b in (0, 1):
            print(a, b, "->", neurone(a, b))


def perceptron_complet():
    """b003 : la boîte noire d'une quinzaine de lignes, entraînée sur le ET."""
    def predire(w, b, x):
        s = w[0] * x[0] + w[1] * x[1] + b
        return 1 if s > 0 else 0

    donnees = [((0, 0), 0), ((0, 1), 0),
               ((1, 0), 0), ((1, 1), 1)]

    w, b, lr = [0, 0], 0, 1

    for _epoque in range(10):
        for x, y in donnees:
            erreur = y - predire(w, b, x)
            w[0] += lr * erreur * x[0]
            w[1] += lr * erreur * x[1]
            b += lr * erreur

    print("poids:", w, "biais:", b)
    print([predire(w, b, x) for x, _ in donnees])


def somme_ponderee_course():
    """b007 : aller courir ou pas ? Chaque entrée a son bouton de volume."""
    entrees = [1, 0, 1]   # soleil, pluie, ami
    poids = [0.6, -0.9, 0.4]
    somme = 0
    for x, w in zip(entrees, poids):
        somme += x * w
    print("somme pondérée :", round(somme, 2))


def biais_humeur():
    """b008 : mêmes entrées, mêmes poids, deux humeurs donc deux biais."""
    def decide(entrees, poids, biais):
        s = sum(x * w for x, w in zip(entrees, poids))
        return 1 if s + biais > 0 else 0

    entrees = [1, 0, 1]
    poids = [0.6, -0.9, 0.4]
    print("motivé  :", decide(entrees, poids, -0.5))
    print("flemmard:", decide(entrees, poids, -1.2))


def droite_sans_biais():
    """b009 : sans biais, la frontière passe forcément par le point (0, 0)."""
    print("Frontière de décision : w1*x1 + w2*x2 + b = 0")
    print("Sans biais, le point (0, 0) donne toujours une somme nulle :")
    for w1, w2 in [(1, 1), (2, -1), (-3, 5)]:
        print(f"  w=({w1}, {w2}) -> somme en (0, 0) = {w1 * 0 + w2 * 0}")
    print("La droite pivote autour de l'origine sans jamais se déplacer.")
    print("Les poids font tourner la droite, le biais la fait glisser.")


def fonction_seuil():
    """b010 : la marche d'escalier de Rosenblatt, sans aucun entre-deux."""
    for z in [-2.5, -0.1, 0, 0.1, 3]:
        print(z, "->", seuil(z))


def fonction_relu():
    """b012 : ReLU, c'est littéralement max(0, z), avec sa pente."""
    pente = pente_relu
    for z in [-3, -0.5, 0, 0.5, 2, 10]:
        print(z, "->", relu(z), "| pente", pente(z))


def seuil_contre_relu():
    """b011 et b013 : interrupteur, variateur et rampe côte à côte."""
    print("    z | seuil  pente | sigmoïde |  relu  pente")
    for z in [-2, -0.5, 0.5, 2]:
        # La pente du seuil vaut 0 partout (sauf pile sur la marche).
        print(f"{z:>5} | {seuil(z):>5}  {0:>5} | {sigmoide(z):>8.3f} | "
              f"{relu(z):>5}  {pente_relu(z):>5}")
    print("Le seuil n'offre aucune pente : Rosenblatt utilisait une autre")
    print("règle, qui regarde seulement si la réponse est juste ou fausse.")


def executer():
    """Lance tous les blocs du chapitre 1."""
    sous_titre("b001 - Un neurone réglé à la main se comporte comme un ET")
    porte_et_a_la_main()
    sous_titre("b003 - Le perceptron complet apprend seul la porte ET")
    perceptron_complet()
    sous_titre("b007 - La somme pondérée : aller courir ou pas ?")
    somme_ponderee_course()
    sous_titre("b008 - Le biais : la hauteur de la barre à franchir")
    biais_humeur()
    sous_titre("b009 - Sans biais, la droite est clouée à l'origine")
    droite_sans_biais()
    sous_titre("b010 - La fonction seuil")
    fonction_seuil()
    sous_titre("b012 - ReLU et sa pente")
    fonction_relu()
    sous_titre("b013 - Seuil, sigmoïde et ReLU côte à côte")
    seuil_contre_relu()
