"""Chapitre 1 : l'accroche (l'épée fantôme) et « tout est objet »."""

from outils import bloc, titre


def accroche_epee_partagee():
    """[b001] On donne une épée à Alice... et toute l'équipe la reçoit."""
    bloc("b001", "L'épée qui apparaît chez tout le monde")

    class Joueur:
        inventaire = []  # attribut de CLASSE : une seule liste pour tous

        def __init__(self, nom):
            self.nom = nom

    noms = ["Alice", "Bob", "Chloé", "David"]
    equipe = [Joueur(n) for n in noms]
    equipe[0].inventaire.append("épée")  # on ne touche qu'à Alice...
    for j in equipe:
        print(j.nom, j.inventaire)  # ... et pourtant tout le monde est armé


def accroche_remplacement():
    """[b002] Presque la même ligne, comportement opposé."""
    bloc("b002", "Remplacer la liste au lieu de la modifier")

    class Joueur:
        inventaire = []

    alice = Joueur()
    bob = Joueur()
    alice.inventaire = ["bouclier"]  # affectation : seule Alice change
    print(alice.inventaire)
    print(bob.inventaire)


def tout_a_un_type():
    """[b005] Chaque valeur est un objet qui a un type."""
    bloc("b005", "Tout a un type, même les fonctions")

    def saluer():
        return "bonjour"

    print(type(42))
    print(type("salut"))
    print(type(saluer))  # une fonction est une valeur comme une autre
    print(type(print))


def attributs_sur_une_fonction():
    """[b006] Un objet porte des attributs, rangés dans son __dict__."""
    bloc("b006", "Coller un post-it sur une fonction")

    def saluer():
        return "bonjour"

    saluer.compteur = 0  # attribut ajouté à la main
    saluer.compteur += 1
    print(saluer.__name__)
    print(saluer.compteur)
    print(saluer.__dict__)  # l'espace de noms : un simple dictionnaire


def lancer():
    titre("Chapitre 1 - L'épée fantôme et « tout est objet »")
    accroche_epee_partagee()
    accroche_remplacement()
    print()
    print("La question pour tout l'épisode :  objet.attribut  -> où Python cherche-t-il ?")
    tout_a_un_type()
    attributs_sur_une_fonction()
