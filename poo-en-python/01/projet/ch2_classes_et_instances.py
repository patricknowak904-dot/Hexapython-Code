"""Chapitre 2 : une classe est un objet, une instance en est un autre."""

from outils import bloc, titre


def la_classe_est_un_objet():
    """[b008] Le mot-clé class fabrique un vrai objet."""
    bloc("b008", "Une classe est un objet")

    class Joueur:
        pass

    print(type(Joueur))  # type : on y revient dans l'épisode 12 (métaclasses)
    print(Joueur.__name__)
    Alias = Joueur  # un deuxième nom pour le même objet
    print(Alias is Joueur)


def le_moule_et_le_gateau():
    """[b009] L'instance est un objet distinct, relié à sa classe."""
    bloc("b009", "Le moule (classe) et le gâteau (instance)")

    class Joueur:
        pass

    alice = Joueur()
    print(alice.__class__ is Joueur)  # le fil qui relie l'instance à sa classe
    print(alice is Joueur)  # le gâteau n'est pas le moule
    print(isinstance(alice, Joueur))


def deux_dictionnaires():
    """[b010] L'instance et la classe ont chacune leur espace de noms."""
    bloc("b010", "Deux dictionnaires séparés")

    class Joueur:
        jeu = "Donjon"
        def __init__(self, nom):
            self.nom = nom
        def saluer(self):
            return "Salut, " + self.nom

    alice = Joueur("Alice")
    print(alice.__dict__)  # seulement ce qui appartient à alice
    noms = [k for k in Joueur.__dict__
            if not k.startswith("__")]  # on filtre les noms techniques
    print(noms)
    print("nom" in Joueur.__dict__)


def lancer():
    titre("Chapitre 2 - Classes, instances et espaces de noms")
    print("Image : chaque objet a son casier (__dict__), la classe a l'armoire commune.")
    la_classe_est_un_objet()
    le_moule_et_le_gateau()
    deux_dictionnaires()
