"""Chapitre 4 : les pièges du premier neurone (blocs b039 à b043)."""
import math

from neurone import pente_relu, relu, sous_titre


def oubli_du_biais():
    """b039 : la porte NON-ET, avec et sans biais."""
    def marche(z):
        return 1 if z > 0 else 0

    nand = [((0, 0), 1), ((0, 1), 1),
            ((1, 0), 1), ((1, 1), 0)]

    def entrainer(avec_biais):
        w1, w2, b = 0, 0, 0
        for _ in range(20):
            for (x1, x2), y in nand:
                e = y - marche(w1 * x1 + w2 * x2 + b)
                w1 += e * x1
                w2 += e * x2
                if avec_biais:
                    b += e
        return [marche(w1 * x1 + w2 * x2 + b)
                for (x1, x2), _ in nand]

    print("sans biais :", entrainer(False))
    print("avec biais :", entrainer(True))


def taux_sans_effet():
    """b040 : sur une marche partant de zéro, le taux ne change rien."""
    def marche(z):
        return 1 if z > 0 else 0

    et = [((0, 0), 0), ((0, 1), 0),
          ((1, 0), 0), ((1, 1), 1)]

    def entrainer(taux):
        w1, w2, b = 0, 0, 0
        for _ in range(20):
            for (x1, x2), y in et:
                e = y - marche(w1 * x1 + w2 * x2 + b)
                w1 += taux * e * x1
                w2 += taux * e * x2
                b += taux * e
        return w1, w2, b

    for taux in [1, 0.25, 10]:
        print("taux", taux, "->", entrainer(taux))


def pentes_des_activations():
    """b041 : la question qui compte, c'est la pente."""
    def marche(z):
        return 1 if z > 0 else 0

    def sigmoide(z):
        return 1 / (1 + math.exp(-z))

    def pente(f, z, h=0.001):
        return round((f(z + h) - f(z - h)) / (2 * h), 3)

    print("z", "marche", "sigmoide", "relu")
    for z in [-2, -0.5, 0.5, 2]:
        print(z, pente(marche, z), pente(sigmoide, z),
              pente(relu, z))


def entrainer_relu(biais_initial, pas=100, taux=0.1):
    """Descente de gradient sur un neurone ReLU (régression, erreur quadratique).

    Renvoie (erreur avant, erreur après, poids, biais, sorties finales).
    """
    exemples = [((0.5, 1.0), 2.0), ((1.0, 0.2), 1.0), ((0.8, 0.8), 1.5)]
    w = [0.3, 0.2]
    b = biais_initial

    def erreur_moyenne():
        return sum((relu(w[0] * x[0] + w[1] * x[1] + b) - y) ** 2
                   for x, y in exemples) / len(exemples)

    avant = erreur_moyenne()
    for _ in range(pas):
        gw = [0.0, 0.0]
        gb = 0.0
        for x, y in exemples:
            z = w[0] * x[0] + w[1] * x[1] + b
            # Si la pente de ReLU vaut 0, aucune correction ne passe.
            d = (relu(z) - y) * pente_relu(z)
            gw[0] += d * x[0]
            gw[1] += d * x[1]
            gb += d
        w = [w[0] - taux * gw[0], w[1] - taux * gw[1]]
        b -= taux * gb
    sorties = [round(relu(w[0] * x[0] + w[1] * x[1] + b), 2) for x, _ in exemples]
    return avant, erreur_moyenne(), w, b, sorties


def neurone_relu_mort():
    """b042 : le tournesol derrière son mur."""
    for nom, biais in (("neurone vivant", 0.0), ("neurone mort  ", -5.0)):
        avant, apres, w, b, sorties = entrainer_relu(biais)
        print(f"{nom} : erreur {avant:.3f} -> {apres:.3f} | "
              f"poids [{w[0]:.2f}, {w[1]:.2f}] biais {b:.2f} | sorties {sorties}")
    print("Le neurone mort sort 0 partout : pente nulle, plus aucune correction.")


def quatre_reflexes():
    """b043 : la liste de vérification d'un neurone qui refuse d'apprendre."""
    reflexes = [
        "1. Le biais est-il présent et mis à jour à chaque correction ?",
        "2. Une droite peut-elle séparer les deux catégories ?",
        "   (poids qui repassent par les mêmes valeurs = probablement non)",
        "3. Le taux : inutile sur une marche partant de zéro,",
        "   indispensable avec une sigmoïde ou une ReLU.",
        "4. Avec ReLU : combien de neurones sortent 0 sur tous les exemples ?",
    ]
    for ligne in reflexes:
        print(ligne)


def executer():
    """Lance tous les blocs du chapitre 4."""
    sous_titre("b039 - Le bug silencieux : oublier le biais")
    oubli_du_biais()
    sous_titre("b040 - Le taux d'apprentissage ne change rien ici")
    taux_sans_effet()
    sous_titre("b041 - La pente de trois activations")
    pentes_des_activations()
    sous_titre("b042 - Le neurone ReLU mort")
    neurone_relu_mort()
    sous_titre("b043 - Quatre réflexes de débogage")
    quatre_reflexes()
