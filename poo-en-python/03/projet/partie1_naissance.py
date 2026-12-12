"""Partie 1 - La naissance d'un objet : __new__ fabrique, __init__ décore.

Blocs [b001] à [b009] de l'épisode.
"""

from outils import erreur_attendue, titre, titre_partie


def demo_init_couteau_suisse():
    """[b001] Un seul __init__ qui teste le type de ce qu'il reçoit."""
    titre("b001", "Le __init__ « couteau suisse »")

    class Date:
        def __init__(self, valeur):
            if isinstance(valeur, str):
                a, m, j = map(int, valeur.split("-"))
            elif isinstance(valeur, tuple):
                a, m, j = valeur
            else:
                raise TypeError("format inconnu")
            self.annee, self.mois, self.jour = a, m, j

    print(Date("2024-03-15").jour)
    print(Date((2024, 3, 15)).mois)


def demo_couteau_suisse_qui_craque():
    """[b002] Six mois plus tard : la règle recopiée dans chaque branche... sauf une."""
    titre("b002", "Le couteau suisse craque : une branche a oublié la règle")

    class Date:
        def __init__(self, valeur):
            if isinstance(valeur, str):
                a, m, j = map(int, valeur.split("-"))
                if not 1 <= m <= 12:
                    raise ValueError(f"mois invalide : {m}")
            elif isinstance(valeur, tuple):
                a, m, j = valeur
                if not 1 <= m <= 12:
                    raise ValueError(f"mois invalide : {m}")
            elif isinstance(valeur, dict):
                # Branche ajoutée par un collègue : la validation n'a pas été recopiée.
                a, m, j = valeur["annee"], valeur["mois"], valeur["jour"]
            else:
                raise TypeError("format inconnu")
            self.annee, self.mois, self.jour = a, m, j

    print("Par la porte du texte :")
    with erreur_attendue(ValueError):
        Date("2024-13-01")
    d = Date({"annee": 2024, "mois": 13, "jour": 1})
    print("Par la porte du dictionnaire : mois =", d.mois, "-> accepté, c'est le bug !")


def demo_une_seule_porte():
    """[b003] Un __init__ qui valide, des @classmethod qui traduisent."""
    titre("b003", "Un seul gardien, plusieurs portes (@classmethod)")

    class Date:
        def __init__(self, annee, mois, jour):
            if not 1 <= mois <= 12:
                raise ValueError("mois invalide")
            self.annee, self.mois, self.jour = annee, mois, jour

        @classmethod
        def from_iso(cls, texte):
            return cls(*map(int, texte.split("-")))

        @classmethod
        def from_tuple(cls, t):
            return cls(*t)

    print(Date.from_iso("2024-03-15").jour)
    print(Date.from_tuple((2024, 7, 1)).mois)


def demo_deux_temps():
    """[b005] Date(...) déclenche __new__ puis __init__ : on le fait à la main."""
    titre("b005", "Date(2024, 3, 15) : __new__, puis __init__")

    class Date:
        def __init__(self, annee, mois, jour):
            self.annee, self.mois, self.jour = annee, mois, jour

    # Ce que Python fait pour nous quand on écrit Date(2024, 3, 15) :
    objet = Date.__new__(Date)          # 1. le potier sort le vase brut
    print("Après __new__  :", vars(objet))
    Date.__init__(objet, 2024, 3, 15)   # 2. il le peint (remplit le __dict__)
    print("Après __init__ :", vars(objet))

    d = Date(2024, 3, 15)  # les deux étapes d'un seul coup
    print("Date(2024, 3, 15) :", vars(d))


def demo_vase():
    """[b006] Une classe qui raconte sa propre naissance."""
    titre("b006", "Le Vase : fabrication puis décoration")

    class Vase:
        def __new__(cls, *args):
            print("__new__ : on fabrique l'objet")
            return super().__new__(cls)

        def __init__(self, couleur):
            print("__init__ : on le décore en", couleur)
            self.couleur = couleur

    v = Vase("bleu")
    print(v.couleur)


def demo_bizarre():
    """[b007] Si __new__ ne renvoie pas une instance de la classe, pas de __init__."""
    titre("b007", "__new__ a le dernier mot")

    class Bizarre:
        def __new__(cls):
            return 42

        def __init__(self):
            print("jamais appelé")

    x = Bizarre()
    print(x, type(x))


def demo_prix_rate():
    """[b008] Arrondir un float dans __init__ : trop tard, il est déjà figé."""
    titre("b008", "Prix(float) : l'arrondi dans __init__ ne sert à rien")

    class Prix(float):
        def __init__(self, valeur):
            self = round(valeur, 2)  # ne change qu'une variable locale !

    p = Prix(3.14159)
    print(p)


def demo_prix_reussi():
    """[b009] / [b045] La bonne porte : __new__, au moment de la fabrication."""
    titre("b009", "Prix(float) corrigé : l'arrondi dans __new__")

    class Prix(float):
        __slots__ = ()

        def __new__(cls, valeur):
            return super().__new__(cls, round(valeur, 2))

    p = Prix(3.14159)
    print(p, type(p).__name__)
    print("__new__  : reçoit cls, fabrique et RENVOIE l'objet.")
    print("__init__ : reçoit self déjà né, ne renvoie rien, le remplit.")


def lancer():
    """Déroule toute la partie 1."""
    titre_partie("Partie 1 - La naissance d'un objet")
    for demo in (
        demo_init_couteau_suisse,
        demo_couteau_suisse_qui_craque,
        demo_une_seule_porte,
        demo_deux_temps,
        demo_vase,
        demo_bizarre,
        demo_prix_rate,
        demo_prix_reussi,
    ):
        demo()
