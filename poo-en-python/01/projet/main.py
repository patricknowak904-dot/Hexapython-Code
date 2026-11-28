"""HexaPython - Saison POO, épisode 1.

Tout est objet : ce que Python fait vraiment quand tu écris class.

Point d'entrée : lance tous les chapitres dans l'ordre de la vidéo.
Usage : python main.py
"""

import ch1_tout_est_objet
import ch2_classes_et_instances
import ch3_resolution
import ch4_classe_vs_instance
import ch5_compteurs
import ch6_type_isinstance
import ch7_detective
import ch8_defis
from outils import titre


def recapitulatif():
    """[b043] La fiche à garder sous la main."""
    titre("Récapitulatif de l'épisode")
    points = [
        "Tout est objet : nombres, fonctions, classes et modules ont un type et des attributs.",
        "Chaque objet range ses propres noms dans son espace de noms : son __dict__.",
        "Une classe et ses instances sont deux objets distincts, reliés par __class__.",
        "Lecture d'un attribut : instance -> classe -> parents -> object (sinon AttributeError).",
        "Écriture avec = : toujours dans l'objet visé, sans jamais remonter.",
        "Muter (append...) agit sur l'objet trouvé, où qu'il soit rangé : attention au partage !",
        "type() donne la classe exacte, isinstance() accepte aussi les parents.",
        "Réflexe : l'état d'un objet se crée dans __init__ avec self ; le comportement reste dans la classe.",
    ]
    for numero, point in enumerate(points, start=1):
        print(f"{numero}. {point}")


def main():
    print("HexaPython - POO en Python - Épisode 1")
    print("Tout est objet : ce que Python fait vraiment quand tu écris class")

    ch1_tout_est_objet.lancer()
    ch2_classes_et_instances.lancer()
    ch3_resolution.lancer()
    ch4_classe_vs_instance.lancer()
    ch5_compteurs.lancer()
    ch6_type_isinstance.lancer()
    ch7_detective.lancer()
    ch8_defis.lancer()
    recapitulatif()

    print()
    print("Prochain épisode : Encapsulation à la Python, property, protégé et mangling.")
    print("À très vite !")


if __name__ == "__main__":
    main()
