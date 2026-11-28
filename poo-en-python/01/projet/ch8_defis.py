"""Chapitre 8 : les deux défis de prédiction, et le problème du prochain épisode."""

from outils import bloc, origine, titre


def defi_equipe():
    """[b034] + [b035] Défi : que valent b.membres et b.score ?"""
    bloc("b034/b035", "Défi n°1 : l'équipe")

    class Equipe:
        membres = []
        score = 0

        def ajouter(self, nom):
            self.membres.append(nom)  # MUTE la liste trouvée dans la classe
            self.score += 10  # RÉASSIGNE : écrit dans la poche de l'instance

    a = Equipe()
    b = Equipe()
    a.ajouter("Alice")
    print(b.membres, b.score)
    print(a.__dict__)
    print(Equipe.membres)


def defi_equipe_corrige():
    """[b036] L'état descend dans __init__, le comportement reste dans la classe."""
    bloc("b036", "Défi n°1 corrigé")

    class Equipe:
        def __init__(self):
            self.membres = []
            self.score = 0

        def ajouter(self, nom):
            self.membres.append(nom)
            self.score += 10

    a = Equipe()
    b = Equipe()
    a.ajouter("Alice")
    print(b.membres, b.score)
    print(a.membres, a.score)
    print(sorted(a.__dict__))


def defi_partie():
    """[b041] + [b042] Défi final : q a-t-il reçu le score de p ?"""
    bloc("b041/b042", "Défi n°2 : la partie")

    class Partie:
        niveau = 1
        scores = []

        def __init__(self, nom):
            self.nom = nom

    p = Partie("p")
    q = Partie("q")
    p.niveau = 5  # affectation : étiquette dans la poche de p
    p.scores.append(10)  # mutation : la liste partagée de la classe
    print(q.niveau)
    print(q.scores)
    print(origine(p, "niveau"))
    print(origine(p, "scores"))


def defi_partie_corrige():
    """Bonus : la même partie, avec l'état rangé dans __init__."""
    bloc("bonus", "Défi n°2 corrigé")

    class Partie:
        niveau = 1  # un nombre : ne peut être que remplacé, aucun danger

        def __init__(self, nom):
            self.nom = nom
            self.scores = []  # une liste par partie

    p = Partie("p")
    q = Partie("q")
    p.niveau = 5
    p.scores.append(10)
    print(q.niveau)
    print(q.scores)
    print(origine(p, "scores"))


def poche_grande_ouverte():
    """[b044] N'importe qui peut écrire dans la poche : sujet de l'épisode 2."""
    bloc("b044", "La poche grande ouverte")

    class Joueur:
        def __init__(self, nom, pv):
            self.nom = nom
            self.pv = pv

    alice = Joueur("Alice", 100)
    alice.pv = -500  # Python accepte sans broncher...
    print(alice.pv)
    print(alice.__dict__)


def lancer():
    titre("Chapitre 8 - Les défis")
    defi_equipe()
    defi_equipe_corrige()
    defi_partie()
    defi_partie_corrige()
    poche_grande_ouverte()
