"""HexaPython - Saison « POO en Python » - Épisode 2

Encapsulation à la Python : @property, _protégé et __mangling.

Ce programme rejoue, dans l'ordre de la vidéo, tous les exemples montrés à
l'écran. Pour chaque bloc, il affiche la sortie obtenue et vérifie qu'elle
correspond à la sortie annoncée dans l'épisode.

Lancement :  python main.py
"""

import partie1_probleme
import partie2_proprietes
import partie3_underscores
import partie4_bonnes_pratiques
import partie5_assemblage
import partie6_defi_thermostat
from outils import LARGEUR, bilan


def afficher_generique():
    """Bandeau d'ouverture de l'épisode."""
    print("#" * LARGEUR)
    print("  HexaPython - POO en Python - Épisode 2")
    print("  Encapsulation à la Python : @property, _protégé et __mangling")
    print("#" * LARGEUR)


def afficher_bilan():
    """Résumé final : combien de démonstrations collent à la vidéo."""
    resultat = bilan()
    total = resultat["conformes"] + resultat["differentes"]
    print()
    print("#" * LARGEUR)
    print(f"  Bilan : {resultat['conformes']}/{total} sorties conformes à l'épisode")
    if resultat["differentes"]:
        print("  Certaines sorties diffèrent : relisez les blocs signalés.")
    else:
        print("  Tout est conforme. À vous de jouer avec le Thermostat !")
    print("  Prochain épisode : __new__, __init__ et constructeurs alternatifs.")
    print("#" * LARGEUR)


def main():
    afficher_generique()
    # Chaque partie suit la progression de la vidéo.
    for partie in (
        partie1_probleme,
        partie2_proprietes,
        partie3_underscores,
        partie4_bonnes_pratiques,
        partie5_assemblage,
        partie6_defi_thermostat,
    ):
        partie.lancer()
    afficher_bilan()


if __name__ == "__main__":
    main()
