"""HexaPython - L'Intelligence Artificielle de A à Z
Épisode 2 : la descente de gradient (point d'entrée).

Lancez simplement :  python main.py
Tout s'exécute seul, sans clavier ni réseau, avec des résultats déterministes.
"""

import random

import defi
import derivee
import methodes
import montagne
import paysage
import pieges
import taux
import taxi
from outils import titre, sous_titre


def introduction():
    """Blocs b001 à b004 : pourquoi la grille de l'épisode 1 ne suffit plus."""
    titre("HexaPython - Épisode 2 : la descente de gradient")
    print("Une bille sans carte ni boussole : elle ne sent que la pente sous elle.")
    sous_titre("b002 - Le coût de la recherche exhaustive")
    essais_grille = 100 ** 2
    print(f"Épisode 1 : 2 boutons x 100 crans = {essais_grille} essais, instantané.")
    print("GPT-3 : 175 milliards de boutons -> 100 puissance 175 milliards d'essais.")
    print("Impossible : il faut une méthode qui ne teste presque rien.")


def recapitulatif():
    """Blocs b050, b055 et b056 : ce qu'il faut retenir."""
    titre("RÉCAPITULATIF")
    points = [
        "La dérivée : la pente sous vos pieds (signe = direction, taille = raideur).",
        "Le gradient : une dérivée par bouton, il pointe vers la montée la plus raide.",
        "Le pas : position = position - taux * gradient, toujours la même ligne.",
        "Taux trop petit : la bille rampe. Trop grand : elle rebondit puis diverge.",
        "La courbe du coût est le thermomètre qui vous dit tout cela.",
        "Batch : tout lire avant chaque pas. SGD : un seul exemple. Mini-batch : un paquet.",
        "Quand ça coince : signe, puis taille du pas, puis échelle des variables.",
    ]
    for numero, point in enumerate(points, start=1):
        print(f"{numero}. {point}")
    print()
    print("La règle du randonneur, qui ne vous quittera plus :")
    print("    position = position - taux * pente")
    print()
    print("Prochain épisode : la régression logistique, pour repérer les spams.")


def main():
    random.seed(42)  # par principe : chaque module fixe aussi ses propres graines
    introduction()
    derivee.demo()            # b005 à b010
    paysage.demo_gradient()   # b011 à b015
    taxi.demo()               # b016 à b019
    paysage.demo_minimums()   # b020 et b037
    taux.demo()               # b021 à b029, b043, b044
    methodes.demo()           # b030 à b042
    pieges.demo()             # b045 à b047
    montagne.demo()           # b048, b049
    defi.demo()               # b051 à b057
    recapitulatif()


if __name__ == "__main__":
    main()
