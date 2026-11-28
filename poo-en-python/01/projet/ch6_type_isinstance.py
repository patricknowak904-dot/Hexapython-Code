"""Chapitre 6 : type() et isinstance(), l'héritage, et le type des classes."""

from outils import bloc, titre


# Classe définie au niveau du module pour l'exemple [b029].
# Remarque : dans la vidéo, le code est exécuté comme script principal,
# d'où l'affichage <class '__main__.Joueur'>. Ici, la classe vit dans le
# module ch6_type_isinstance : c'est donc ce nom qui apparaît à la place de __main__.
class Joueur:
    def __init__(self, nom):
        self.nom = nom


def type_ou_isinstance():
    """[b029] type est strict, isinstance accepte la famille."""
    bloc("b029", "type() contre isinstance()")
    alice = Joueur("Alice")
    print(type(alice))
    print(type(alice) is Joueur)
    print(isinstance(alice, Joueur))
    print(isinstance(alice, object))
    print(type(alice) is object)
    print(isinstance(42, (int, str)))  # un tuple : vrai si une classe correspond


def le_gardien_du_parc():
    """[b030] Le gardien trop zélé (type) contre le bon gardien (isinstance)."""
    bloc("b030", "Le gardien du parc")

    class Chien:
        pass

    class GoldenRetriever(Chien):
        pass

    class Caniche(Chien):
        pass

    def gardien_trop_zele(animal):
        return type(animal) is Chien  # vérifie la race exacte

    def bon_gardien(animal):
        return isinstance(animal, Chien)  # vérifie la famille

    visiteurs = [GoldenRetriever(), Caniche(), Chien()]
    for rex in visiteurs:
        nom = type(rex).__name__
        print(f"{nom:<16} trop zélé: {gardien_trop_zele(rex)!s:<6} bon gardien: {bon_gardien(rex)}")


def heritage_et_recherche():
    """[b031] Le dernier étage : les parents."""
    bloc("b031", "La recherche monte jusqu'au parent")

    class Personnage:
        pv = 100
        def se_presenter(self):
            return "Je suis " + self.nom

    class Joueur(Personnage):
        jeu = "Donjon"
        def __init__(self, nom):
            self.nom = nom

    alice = Joueur("Alice")
    print(alice.se_presenter())
    print(alice.pv)
    print("pv" in Joueur.__dict__)
    print("pv" in Personnage.__dict__)
    print(isinstance(alice, Personnage))
    print(type(alice) is Personnage)


def le_type_des_classes():
    """[b033] Une classe est une instance de type (épisode 12 : métaclasses)."""
    bloc("b033", "Le type des classes")

    class Joueur:
        pass

    print(type(Joueur))
    print(type(int))
    print(type(type))  # le serpent qui se mord la queue
    print(isinstance(Joueur, type))
    print(isinstance(Joueur, object))


def lancer():
    titre("Chapitre 6 - type(), isinstance() et héritage")
    type_ou_isinstance()
    le_gardien_du_parc()
    heritage_et_recherche()
    print()
    print("Chemin complet : instance -> classe -> parent -> ... -> object")
    print("(avec plusieurs parents, la règle s'appelle le MRO : épisode 6)")
    le_type_des_classes()
