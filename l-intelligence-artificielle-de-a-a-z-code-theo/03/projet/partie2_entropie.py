"""Partie 2 : l'entropie croisée et le premier entraînement (blocs b012 à b017)."""
import math

from outils import bce, sigmoide, titre

# (points d'exclamation, mot "gratuit") -> spam ?
X_JOUET = [(0, 0), (1, 0), (1, 1), (3, 1), (4, 0), (4, 1)]
Y_JOUET = [0, 0, 0, 1, 1, 1]


def perte_score(z, y):
    """Perte d'entropie croisée exprimée en fonction du score z."""
    p = sigmoide(z)
    return -(y * math.log(p) + (1 - y) * math.log(1 - p))


def proba_jouet(modele, x1, x2):
    """Probabilité de spam pour le modèle (w1, w2, b)."""
    w1, w2, b = modele
    return sigmoide(w1 * x1 + w2 * x2 + b)


def perte_jouet(modele):
    """Entropie croisée moyenne sur les six e-mails d'entraînement."""
    total = 0.0
    for (x1, x2), y in zip(X_JOUET, Y_JOUET):
        p = proba_jouet(modele, x1, x2)
        total -= y * math.log(p) + (1 - y) * math.log(1 - p)
    return total / len(X_JOUET)


def entrainer_jouet(epoques=5000, pas=0.1):
    """Descente de gradient : on accumule (p - y) x mesure, puis on recule d'un pas."""
    w1, w2, b = 0.0, 0.0, 0.0
    n = len(X_JOUET)
    for _ in range(epoques):
        g1 = g2 = gb = 0.0
        for (x1, x2), y in zip(X_JOUET, Y_JOUET):
            e = proba_jouet((w1, w2, b), x1, x2) - y
            g1, g2, gb = g1 + e * x1, g2 + e * x2, gb + e
        w1 -= pas * g1 / n
        w2 -= pas * g2 / n
        b -= pas * gb / n
    return (w1, w2, b)


def demo_mse_plafonnee():
    titre("b012 - L'erreur quadratique est plafonnée")
    for p in [0.5, 0.01]:
        print(f"vrai spam annoncé à {p:.0%} : erreur quadratique = {(1 - p) ** 2:.3f}")
    print("-> l'assurance la plus fausse coûte au plus 1 : elle est trop peu punie.")


def demo_mse_contre_log():
    titre("b013 - Moins le logarithme punit l'assurance fausse")
    for p in [0.9, 0.5, 0.1, 0.01]:
        mse = (1 - p) ** 2
        ce = -math.log(p)
        print(f"p={p}  MSE={mse:.3f}  CE={ce:.3f}")


def demo_bce():
    titre("b014 - Entropie croisée binaire sur quatre e-mails")
    etiquettes = [1, 0, 1, 0]
    probas = [0.8, 0.3, 0.6, 0.1]
    pertes = [bce(y, p) for y, p in zip(etiquettes, probas)]
    for y, p, l in zip(etiquettes, probas, pertes):
        print(f"y={y} p={p} perte={l:.3f}")
    print(f"moyenne = {sum(pertes) / len(pertes):.3f}")
    print(f"référence, modèle qui répond 50 % à tout : {math.log(2):.3f} (log 2)")


def demo_gradient():
    titre("b015 / b016 - Le gradient par rapport à z vaut p - y")
    z, y, h = 0.5, 1, 1e-6
    pente = (perte_score(z + h, y) - perte_score(z - h, y)) / (2 * h)
    print(f"pente mesurée : {pente:.4f}")
    print(f"p - y         : {sigmoide(z) - y:.4f}")
    print("Même règle que la régression linéaire : (prédiction - vérité) x entrée.")


def demo_entrainement():
    titre("b017 - Premier entraînement : six e-mails, deux mesures")
    depart = perte_jouet((0.0, 0.0, 0.0))
    modele = entrainer_jouet()
    print(f"perte au départ : {depart:.3f}")
    print(f"la perte a baissé : {perte_jouet(modele) < depart}")
    justes = sum((proba_jouet(modele, *x) >= 0.5) == (y == 1)
                 for x, y in zip(X_JOUET, Y_JOUET))
    print(f"bonnes réponses : {justes}/6")
    for mail in [(5, 1), (0, 1)]:
        print(mail, "spam" if proba_jouet(modele, *mail) >= 0.5 else "normal")
    w1, w2, b = modele
    print(f"poids appris : w1={w1:.2f}  w2={w2:.2f}  b={b:.2f}"
          f"  (perte finale {perte_jouet(modele):.3f})")
    return modele


def lancer():
    demo_mse_plafonnee()
    demo_mse_contre_log()
    demo_bce()
    demo_gradient()
    return demo_entrainement()
