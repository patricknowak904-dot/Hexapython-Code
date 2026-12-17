"""HexaPython - L'Intelligence Artificielle de A à Z (Code & Théo)
Épisode 6 : Le Neurone Artificiel (Perceptron)

Point d'entrée du projet : lance les chapitres de l'épisode dans l'ordre,
puis enregistre les figures dans le dossier sorties/.

Usage : python main.py
Tests : python -m pytest
"""
import chapitre1_neurone
import chapitre2_apprentissage
import chapitre3_xor
import chapitre4_pieges
import chapitre5_bilan
import figures
from neurone import titre_chapitre

# Chaque chapitre est un module qui expose une fonction executer().
CHAPITRES = [
    ("Chapitre 1 - Le neurone, pièce par pièce", chapitre1_neurone),
    ("Chapitre 2 - La règle de Rosenblatt", chapitre2_apprentissage),
    ("Chapitre 3 - Séparabilité linéaire et problème du XOR", chapitre3_xor),
    ("Chapitre 4 - Les pièges du premier neurone", chapitre4_pieges),
    ("Chapitre 5 - Banc d'essai, défi et bilan", chapitre5_bilan),
]


def main():
    """Déroule tout l'épisode, sans aucune interaction au clavier."""
    print("HexaPython - Saison : L'Intelligence Artificielle de A à Z")
    print("Épisode 6 : Le Neurone Artificiel (Perceptron)")
    for titre, module in CHAPITRES:
        titre_chapitre(titre)
        module.executer()

    titre_chapitre("Figures")
    chemins = figures.generer_figures()
    for chemin in chemins:
        print("figure enregistrée :", f"sorties/{chemin.name}")

    print()
    print("Un neurone seul est une brique, pas un bâtiment.")
    print("Prochain épisode : Construire un Réseau Multi-Couches. À très vite !")


if __name__ == "__main__":
    main()
