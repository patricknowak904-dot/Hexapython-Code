"""Partie 8 : la bille dans sa montagne en 3D (blocs b048 et b049)."""

import graphiques
from outils import titre, sous_titre


def altitude(x, y):
    """Hauteur du sol ; le point le plus bas est en (2, 1), à l'altitude 1.

    Fonctionne aussi avec des tableaux numpy (pour le graphique).
    """
    return (x - 2) ** 2 + 3 * (y - 1) ** 2 + 1


def pente(x, y):
    """Le gradient : une dérivée par direction (est, nord)."""
    return 2 * (x - 2), 6 * (y - 1)


def course_de_la_bille(depart=(-2.0, 3.0), taux=0.1, nb_pas=20):
    """Renvoie toutes les positions de la bille, départ compris."""
    x, y = depart
    trajet = [(x, y)]
    for _ in range(nb_pas):
        gx, gy = pente(x, y)
        x = x - taux * gx
        y = y - taux * gy
        trajet.append((x, y))
    return trajet


def demo():
    titre("PARTIE 8 - La bille dans sa montagne en 3D")

    sous_titre("b048 - La course complète, affichée tous les 5 pas")
    trajet = course_de_la_bille()
    for pas in range(0, len(trajet), 5):
        x, y = trajet[pas]
        print(f"pas {pas:2d} : x={x:.3f} y={y:.3f} alt={altitude(x, y):.3f}")
    print("y se cale vite (pente 3 fois plus raide), x traîne encore.")

    chemin = graphiques.tracer_montagne(altitude, trajet)
    print(f"graphique enregistré : sorties/{chemin.name}")

    sous_titre("b049 - La même boucle que pour les grands modèles")
    print("Deux directions ici, des milliards là-bas : la règle ne change pas.")
