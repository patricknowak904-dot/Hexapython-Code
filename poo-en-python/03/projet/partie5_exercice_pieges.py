"""Partie 5 - L'exercice Couleur, puis les pièges de __new__.

Blocs [b040] à [b045] de l'épisode.
"""

from couleur import Couleur
from outils import erreur_attendue, titre, titre_partie


def afficher_enonce():
    """[b040] L'énoncé de l'exercice."""
    titre("b040", "Exercice : une Couleur immuable")
    print("Couleur hérite de tuple, valide (0..255) dans __new__ seulement,")
    print("et offre from_hex('#ff8000') et from_floats(1.0, 0.5, 0.0).")
    print("Contrainte : les constructeurs alternatifs ne vérifient rien eux-mêmes.")
    print("Essayez d'abord dans votre propre fichier ! La correction est dans couleur.py.")


def demo_correction_couleur():
    """[b041] La correction en action."""
    titre("b041", "Correction de l'exercice Couleur")
    c1 = Couleur(255, 128, 0)
    c2 = Couleur.from_hex("#ff8000")
    c3 = Couleur.from_floats(1.0, 0.5, 0.0)
    print(c1, c2 == c1, c3 == c1)
    print(c1.rouge, len({c1, c2, c3}))
    try:
        Couleur.from_floats(1.2, 0.0, 0.0)
    except ValueError as e:
        print(e)
    print("Aller-retour hexadécimal :", c3.en_hex())


def demo_oubli_du_return():
    """[b042] Le piège le plus sournois : __new__ sans return renvoie None."""
    titre("b042", "Badge(str) : l'oubli du return")

    class Badge(str):
        def __new__(cls, texte):
            propre = texte.strip().upper()
            super().__new__(cls, propre)  # oubli du return

        def __init__(self, texte):
            print("__init__ appelé")

    b = Badge("  vip ")
    print(b)
    print(type(b))

    print("Version corrigée :")

    class BadgeCorrige(str):
        def __new__(cls, texte):
            propre = texte.strip().upper()
            return super().__new__(cls, propre)

        def __init__(self, texte):
            print("__init__ appelé")

    b = BadgeCorrige("  vip ")
    print(repr(b), type(b).__name__)


def demo_contenu_mutable():
    """[b043] / [b044] Un tuple figé qui contient une liste n'est pas figé."""
    titre("b044", "Recette : l'étagère vissée et le tableau effaçable")

    class Recette(tuple):
        __slots__ = ()

        def __new__(cls, nom, ingredients):
            return super().__new__(cls, (nom, ingredients))

    r = Recette("Crêpe", ["farine", "lait"])
    r[1].append("sucre")
    print(r)
    try:
        hash(r)
    except TypeError as err:
        print(err)

    class RecetteFigee(tuple):
        __slots__ = ()

        def __new__(cls, nom, ingredients):
            figes = tuple(ingredients)  # on fige aussi le contenu
            return super().__new__(cls, (nom, figes))

    a = RecetteFigee("Crêpe", ["farine", "lait"])
    b = RecetteFigee("Crêpe", ("farine", "lait"))
    print(hash(a) == hash(b), a == b)
    with erreur_attendue(AttributeError):
        a[1].append("sucre")


def afficher_quand_utiliser_new():
    """[b045] Où s'arrête l'usage raisonnable de __new__."""
    titre("b045", "Quand écrire un __new__ ?")
    print("- quand on hérite d'un type immuable (tuple, float, str, int) ;")
    print("- quand on veut contrôler l'objet renvoyé lui-même.")
    print("Pour tout le reste : __init__ + constructeurs alternatifs en @classmethod.")


def lancer():
    """Déroule toute la partie 5."""
    titre_partie("Partie 5 - Exercice et pièges de __new__")
    for demo in (
        afficher_enonce,
        demo_correction_couleur,
        demo_oubli_du_return,
        demo_contenu_mutable,
        afficher_quand_utiliser_new,
    ):
        demo()
