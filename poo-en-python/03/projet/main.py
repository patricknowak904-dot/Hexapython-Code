"""HexaPython - Saison « POO en Python » - Épisode 3.

__new__, __init__ et constructeurs alternatifs : la naissance d'un objet.

Lancez simplement :  python main.py
Le programme déroule l'épisode dans l'ordre de la vidéo, partie par partie.
Chaque démonstration rappelle le numéro du bloc du script ([b001], [b003]...).
"""

import partie1_naissance
import partie2_methodes
import partie3_constructeurs
import partie4_immuables
import partie5_exercice_pieges
from outils import titre_partie

# Les cinq grandes parties de l'épisode, dans l'ordre de la vidéo.
PARTIES = (
    partie1_naissance,
    partie2_methodes,
    partie3_constructeurs,
    partie4_immuables,
    partie5_exercice_pieges,
)

RECAPITULATIF = (
    "Un objet naît en deux temps : __new__ fabrique, puis __init__ remplit",
    "  (seulement si __new__ a renvoyé une instance de la classe).",
    "Méthode d'instance -> self ; méthode de classe -> cls (pour fabriquer) ;",
    "  méthode statique -> une simple fonction rangée dans la classe.",
    "Constructeurs alternatifs (from_iso, from_tuple, from_file, from_hex...) :",
    "  ils traduisent un format puis délèguent à cls -> une seule validation.",
    "Immuabilité : hériter d'un type figé, tout valider et construire dans",
    "  __new__, ajouter __slots__ = (), figer aussi ce qu'on reçoit de mutable.",
)


def afficher_recapitulatif():
    """[b046] Ce qu'on emporte de l'épisode."""
    titre_partie("Récapitulatif [b046]")
    for ligne in RECAPITULATIF:
        print(ligne)


def main():
    print("HexaPython - POO en Python - Épisode 3")
    print("__new__, __init__ et constructeurs alternatifs : la naissance d'un objet")
    for partie in PARTIES:
        partie.lancer()
    afficher_recapitulatif()
    print()
    print("Prochain épisode : les méthodes spéciales, pour rendre vos objets")
    print("aussi naturels que des int (comparaison, affichage, hachage).")


if __name__ == "__main__":
    main()
