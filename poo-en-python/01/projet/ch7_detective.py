"""Chapitre 7 : l'outil détective origine(), et la différence __dict__ / dir()."""

from outils import bloc, chemin_de_recherche, origine, titre


def premiere_enquete():
    """[b037] Où vit chaque attribut d'alice ?"""
    bloc("b037", "L'outil détective origine()")

    class Joueur:
        jeu = "Donjon"

        def __init__(self, nom):
            self.nom = nom

    alice = Joueur("Alice")
    print(origine(alice, "nom"))
    print(origine(alice, "jeu"))
    print(origine(alice, "__init__"))  # une méthode est un attribut de classe
    print(origine(alice, "__eq__"))  # hérité d'object


def enquete_sur_le_masque():
    """[b038] Le détective suit le masque : classe -> instance -> classe."""
    bloc("b038", "Le détective et le masque")

    class Joueur:
        jeu = "Donjon"

    alice = Joueur()
    print(origine(alice, "jeu"), alice.jeu)
    alice.jeu = "Arène"
    print(origine(alice, "jeu"), alice.jeu)
    del alice.jeu
    print(origine(alice, "jeu"), alice.jeu)


def dict_contre_dir():
    """[b039] __dict__ : ce que l'objet possède. dir() : ce qu'il peut atteindre."""
    bloc("b039", "__dict__ contre dir()")

    class Joueur:
        jeu = "Donjon"

        def __init__(self, nom):
            self.nom = nom

    alice = Joueur("Alice")
    print(list(alice.__dict__))
    print("jeu" in alice.__dict__, "jeu" in dir(alice))
    print("__eq__" in dir(alice))
    print(len(dir(alice)) > 20)


def enquete_detaillee():
    """Bonus : on rejoue toute l'échelle, étage par étage, avec chemin_de_recherche()."""
    bloc("bonus", "Le chemin complet, étage par étage")

    class Personnage:
        pv = 100

    class Joueur(Personnage):
        jeu = "Donjon"

        def __init__(self, nom):
            self.nom = nom

    alice = Joueur("Alice")
    for nom in ["nom", "jeu", "pv", "__repr__", "niveau"]:
        etapes, trouve = chemin_de_recherche(alice, nom)
        resultat = trouve if trouve else "AttributeError !"
        print(f"{nom:<9} : {' -> '.join(etapes):<42} => {resultat}")


def lancer():
    titre("Chapitre 7 - Le détective : instance ou classe ?")
    premiere_enquete()
    enquete_sur_le_masque()
    dict_contre_dir()
    print("Image : l'inventaire de la chambre (__dict__) contre toute la maison (dir).")
    enquete_detaillee()
