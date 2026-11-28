"""Chapitre 5 : le compteur partagé, et le piège de self.nombre += 1."""

from outils import bloc, titre


def compteur_correct():
    """[b026] Un attribut de classe utile : le nombre de joueurs créés."""
    bloc("b026", "Un compteur partagé bien écrit")

    class Joueur:
        nombre = 0

        def __init__(self, nom):
            self.nom = nom
            Joueur.nombre += 1  # on vise la CLASSE, pas self

    Joueur("Alice")
    Joueur("Bob")
    Joueur("Chloé")
    print(Joueur.nombre)


def compteur_casse():
    """[b027] self.nombre += 1 : lecture en haut, écriture en bas."""
    bloc("b027", "Le raccourci qui casse tout en silence")

    class Joueur:
        nombre = 0

        def __init__(self, nom):
            self.nom = nom
            # Équivaut à : self.nombre = self.nombre + 1
            # - la lecture remonte à la classe (0)
            # - l'écriture crée un attribut dans l'instance (1)
            self.nombre += 1

    alice = Joueur("Alice")
    bob = Joueur("Bob")
    print(Joueur.nombre)
    print(alice.nombre, bob.nombre)
    print(alice.__dict__)


def compteur_repare():
    """[b028] La correction tient en un mot : Joueur au lieu de self."""
    bloc("b028", "Le compteur réparé")

    class Joueur:
        nombre = 0

        def __init__(self, nom):
            self.nom = nom
            Joueur.nombre += 1

    alice = Joueur("Alice")
    bob = Joueur("Bob")
    chloe = Joueur("Chloé")
    print(Joueur.nombre)
    print(alice.nombre)
    print("nombre" in alice.__dict__)


def compteur_type_self():
    """Variante évoquée en [b028] : type(self) vise la classe de l'objet."""
    bloc("b028+", "Variante avec type(self)")

    class Joueur:
        nombre = 0

        def __init__(self, nom):
            self.nom = nom
            type(self).nombre += 1  # type(self) renvoie la classe : écriture dans la classe

    Joueur("Alice")
    Joueur("Bob")
    print(Joueur.nombre)


def lancer():
    titre("Chapitre 5 - Les compteurs partagés")
    compteur_correct()
    compteur_casse()
    compteur_repare()
    compteur_type_self()
