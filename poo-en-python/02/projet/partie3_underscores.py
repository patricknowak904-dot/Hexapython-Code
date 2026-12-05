"""Partie 3 : _attribut et __attribut (blocs b017 à b028).

Le tiret bas simple est une convention pour les humains. Le double tiret bas
renomme l'attribut (name mangling) pour éviter les collisions d'héritage :
ce n'est PAS un cadenas.
"""

from outils import demontrer, titre_partie


def demo_b017_contournement():
    """L'attribut interne reste à portée de main : l'invariant saute."""

    class CompteBancaire:
        def __init__(self, titulaire, solde=0):
            self.titulaire = titulaire
            self.solde = solde

        @property
        def solde(self):
            return self._solde

        @solde.setter
        def solde(self, valeur):
            if valeur < 0:
                raise ValueError("solde négatif interdit")
            self._solde = valeur

    compte = CompteBancaire("Léa", 100)
    compte._solde = -1000
    print(compte.solde)
    print(compte.__dict__)


def demo_b018_tiret_bas_simple():
    """Le tiret bas simple ne bloque rien : c'est une corde de velours."""

    class CompteBancaire:
        def __init__(self, solde):
            self._solde = solde

        @property
        def solde(self):
            return self._solde

    compte = CompteBancaire(100)
    compte._solde = -500
    print(compte.solde)


def demo_b020_import_etoile():
    """Le seul effet technique du tiret bas simple : l'import étoile.

    Le module banque.py contient taux (public) et _secret (interne).
    Le module import_etoile.py fait « from banque import * » à son niveau
    supérieur : on regarde ensuite quels noms ont traversé.
    """
    import import_etoile

    espace = vars(import_etoile)  # les globales de import_etoile.py
    print(espace["taux"])
    print("_secret" in espace)

    # Importé explicitement par son nom, le nom interne reste accessible.
    from banque import _secret
    print(_secret)


def demo_b021_name_mangling():
    """Le double tiret bas renomme l'attribut en _Classe__nom."""

    class CompteBancaire:
        def __init__(self, solde):
            self.__solde = solde

    compte = CompteBancaire(100)
    try:
        print(compte.__solde)
    except AttributeError as erreur:
        print("Refusé :", erreur)
    print(compte.__dict__)


def demo_b023_cadenas_en_carton():
    """Avec le nom long, on écrit quand même dedans : pas une sécurité."""

    class CompteBancaire:
        def __init__(self, solde):
            self.__solde = solde

        def lire(self):
            return self.__solde

    compte = CompteBancaire(100)
    compte._CompteBancaire__solde = -500
    print(compte.lire())


def demo_b025_collision_heritage():
    """Le bug : la sous-classe écrase _plafond sans le savoir."""

    class CompteBancaire:
        def __init__(self, solde):
            self._solde = solde
            self._plafond = 1000  # euros par retrait

        def peut_retirer(self, montant):
            return montant <= self._plafond

    class CompteJeune(CompteBancaire):
        def __init__(self, solde):
            super().__init__(solde)
            self._plafond = 3  # retraits par mois

    compte = CompteJeune(500)
    print(compte.peut_retirer(50))
    print(compte.__dict__)


def demo_b026_mangling_evite_collision():
    """La réparation : chaque classe a son propre tiroir __plafond."""

    class CompteBancaire:
        def __init__(self):
            self.__plafond = 500

        def plafond_retrait(self):
            return self.__plafond

    class Livret(CompteBancaire):
        def __init__(self):
            super().__init__()
            self.__plafond = 22950

        def plafond_depot(self):
            return self.__plafond

    livret = Livret()
    print(livret.plafond_retrait())
    print(livret.plafond_depot())
    print(sorted(vars(livret)))


def demo_b024_b028_regle_de_choix():
    """Récapitulatif des règles de choix (pas de vérification de sortie)."""
    regles = [
        ("attribut", "public, par défaut : on fait confiance aux utilisateurs"),
        ("_attribut", "détail interne qui peut changer (convention)"),
        ("__attribut", "classe pensée pour être héritée (anti-collision)"),
        ("@property", "dès qu'une valeur doit obéir à une règle"),
    ]
    for nom, usage in regles:
        print(f"{nom:<12} -> {usage}")


def lancer():
    titre_partie("PARTIE 3 - Tiret bas simple, double tiret bas et mangling")
    demontrer("b017", "Contourner la propriété par _solde",
              demo_b017_contournement,
              ("-1000", "{'titulaire': 'Léa', '_solde': -1000}"))
    demontrer("b018", "Le tiret bas simple ne verrouille rien",
              demo_b018_tiret_bas_simple, ("-500",))
    demontrer("b020", "L'import étoile laisse _secret à la maison",
              demo_b020_import_etoile, ("2", "False", "42"))
    demontrer("b021", "Le name mangling : _CompteBancaire__solde",
              demo_b021_name_mangling,
              ("Refusé : 'CompteBancaire' object has no attribute '__solde'",
               "{'_CompteBancaire__solde': 100}"))
    demontrer("b023", "Le soi-disant cadenas s'ouvre avec le nom long",
              demo_b023_cadenas_en_carton, ("-500",))
    demontrer("b025", "Le bug de collision avec un tiret bas simple",
              demo_b025_collision_heritage,
              ("False", "{'_solde': 500, '_plafond': 3}"))
    demontrer("b026", "Le double tiret bas évite la collision",
              demo_b026_mangling_evite_collision,
              ("500", "22950", "['_CompteBancaire__plafond', '_Livret__plafond']"))
    demontrer("b028", "La règle de choix, dans l'ordre",
              demo_b024_b028_regle_de_choix)
