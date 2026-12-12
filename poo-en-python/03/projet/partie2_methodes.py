"""Partie 2 - Trois sortes de méthodes : instance, classe, statique.

Blocs [b010] à [b017] de l'épisode.
"""

from outils import titre, titre_partie


def demo_premiere_classmethod():
    """[b010] from_iso reçoit la classe dans cls et l'appelle."""
    titre("b010", "Une première méthode de classe : from_iso")

    class Date:
        def __init__(self, annee, mois, jour):
            self.annee = annee
            self.mois = mois
            self.jour = jour

        @classmethod
        def from_iso(cls, texte):
            a, m, j = texte.split("-")
            return cls(int(a), int(m), int(j))

    d = Date.from_iso("2024-03-15")
    print(d.annee, d.mois, d.jour)
    print(type(d).__name__)


def demo_cls_contre_nom_en_dur():
    """[b011] / [b012] cls respecte les sous-classes, le nom en dur les trahit."""
    titre("b012", "cls contre Date écrit en dur")

    class Date:
        def __init__(self, annee, mois, jour):
            self.annee, self.mois, self.jour = annee, mois, jour

        @classmethod
        def from_iso(cls, texte):
            a, m, j = (int(x) for x in texte.split("-"))
            return cls(a, m, j)

        @classmethod
        def from_iso_fige(cls, texte):
            a, m, j = (int(x) for x in texte.split("-"))
            return Date(a, m, j)  # nom en dur : ignore la sous-classe

    class DateFR(Date):
        def affiche(self):
            j, m = self.jour, self.mois
            return f"{j:02d}/{m:02d}/{self.annee}"

    d1 = DateFR.from_iso("2024-03-15")
    d2 = DateFR.from_iso_fige("2024-03-15")
    print(type(d1).__name__, d1.affiche())
    print(type(d2).__name__)
    print(hasattr(d2, "affiche"))


def demo_classmethod_sur_instance():
    """[b013] Appelée sur une instance, la méthode reçoit quand même la classe."""
    titre("b013", "Une méthode de classe appelée depuis une instance")

    class Date:
        def __init__(self, annee, mois, jour):
            self.annee = annee
            self.mois = mois
            self.jour = jour

        @classmethod
        def qui_suis_je(cls):
            return cls.__name__

    d = Date(2024, 3, 15)
    print(Date.qui_suis_je())
    print(d.qui_suis_je())


def demo_staticmethod():
    """[b014] Une méthode statique : une fonction rangée dans la classe."""
    titre("b014", "@staticmethod : est_bissextile")

    class Date:
        def __init__(self, annee, mois, jour):
            self.annee = annee
            self.mois = mois
            self.jour = jour

        @staticmethod
        def est_bissextile(annee):
            if annee % 400 == 0:
                return True
            return annee % 4 == 0 and annee % 100 != 0

    print(Date.est_bissextile(2024))
    print(Date.est_bissextile(1900))
    print(Date(2000, 1, 1).est_bissextile(2000))


def demo_piege_staticmethod():
    """[b015] Un constructeur en staticmethod ne sait pas qui l'a appelé."""
    titre("b015", "Le piège : un constructeur alternatif en staticmethod")

    class Point:
        def __init__(self, x, y):
            self.x, self.y = x, y

        @staticmethod
        def depuis_tuple(t):
            return Point(t[0], t[1])

        @classmethod
        def from_tuple(cls, t):
            return cls(*t)

    class PointEspace(Point):
        def __init__(self, x, y, z=0):
            super().__init__(x, y)
            self.z = z

    p1 = PointEspace.depuis_tuple((1, 2))
    p2 = PointEspace.from_tuple((1, 2, 3))
    print(type(p1).__name__)
    print(type(p2).__name__)
    print(p2.z)


def afficher_tableau_methodes():
    """[b016] / [b017] Les trois familles côte à côte, avec l'image du garage."""
    titre("b016", "Quelle sorte de méthode choisir ?")
    lignes = [
        ("Ce dont elle a besoin", "Sorte de méthode", "Au garage"),
        ("l'état d'un objet précis", "méthode d'instance (self)", "le mécanicien"),
        ("la classe, pour fabriquer", "@classmethod (cls)", "le chef d'atelier"),
        ("ni l'un ni l'autre", "@staticmethod / fonction", "la calculette"),
    ]
    for besoin, sorte, image in lignes:
        print(f"{besoin:<26} | {sorte:<26} | {image}")


def lancer():
    """Déroule toute la partie 2."""
    titre_partie("Partie 2 - Trois sortes de méthodes")
    for demo in (
        demo_premiere_classmethod,
        demo_cls_contre_nom_en_dur,
        demo_classmethod_sur_instance,
        demo_staticmethod,
        demo_piege_staticmethod,
        afficher_tableau_methodes,
    ):
        demo()
