"""Partie 2 : @property, setter, deleter et invariants (blocs b008 à b016)."""

from outils import demontrer, titre_partie


def demo_b008_propriete_lecture():
    """Un attribut calculé : stocké en centimes, lu en euros."""

    class CompteBancaire:
        def __init__(self, titulaire, centimes):
            self.titulaire = titulaire
            self._centimes = centimes

        @property
        def solde(self):
            return self._centimes / 100

    compte = CompteBancaire("Inès", 12550)
    print(compte.solde)
    print(type(CompteBancaire.__dict__["solde"]))
    # Bonus : sans setter, la propriété est en lecture seule.
    try:
        compte.solde = 0
    except AttributeError:
        print("écriture refusée : AttributeError")
    # solde n'est pas dans le dictionnaire de l'instance : il est recalculé.
    print(compte.__dict__)


def demo_b009_setter():
    """Le setter valide chaque écriture, y compris celle du constructeur."""

    class CompteBancaire:
        def __init__(self, titulaire, solde):
            self.titulaire = titulaire
            self.solde = solde

        @property
        def solde(self):
            return self._solde

        @solde.setter
        def solde(self, valeur):
            if valeur < 0:
                raise ValueError(f"refusé : {valeur}")
            self._solde = valeur

    compte = CompteBancaire("Inès", 100)
    compte.solde = 40
    print(compte.solde)
    for essai in (-1, -250):
        try:
            compte.solde = essai
        except ValueError as erreur:
            print(erreur)
    print(compte.solde)
    print(compte.__dict__)


def demo_b010_fenetre_ouverte():
    """Le piège : __init__ écrit directement dans _solde, sans contrôle."""

    class CompteBancaire:
        def __init__(self, titulaire, solde=0):
            self.titulaire = titulaire
            self._solde = solde  # <- la fenêtre ouverte

        @property
        def solde(self):
            return self._solde

        @solde.setter
        def solde(self, valeur):
            if valeur < 0:
                raise ValueError("solde négatif interdit")
            self._solde = valeur

    compte = CompteBancaire("Léa", -500)
    print(compte.solde)


def demo_b011_reparation_un_caractere():
    """La réparation : dans __init__, on affecte la propriété."""

    class CompteBancaire:
        def __init__(self, titulaire, solde=0):
            self.titulaire = titulaire
            self.solde = solde  # passe par le setter

        @property
        def solde(self):
            return self._solde

        @solde.setter
        def solde(self, valeur):
            if valeur < 0:
                raise ValueError("solde négatif interdit")
            self._solde = valeur

    try:
        CompteBancaire("Léa", -500)
    except ValueError as erreur:
        print("ValueError :", erreur)


def demo_b013_deposer_retirer():
    """Les méthodes passent par la propriété : l'invariant tient."""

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

        def deposer(self, montant):
            self.solde += montant

        def retirer(self, montant):
            self.solde -= montant

    compte = CompteBancaire("Léa", 100)
    compte.retirer(30)
    print(compte.solde)
    try:
        compte.retirer(500)
    except ValueError as e:
        print("Refusé :", e)
    print(compte.solde)
    # Bonus : un dépôt négatif « sournois » passe par le même contrôle.
    try:
        compte.deposer(-1000)
    except ValueError as e:
        print("Dépôt refusé :", e)


def demo_b014_propriete_calculee():
    """Une propriété calculée, en lecture seule, jamais périmée."""

    class CompteBancaire:
        PLAFOND_JOUR = 300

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

        @property
        def retrait_possible(self):
            return min(self.solde, self.PLAFOND_JOUR)

    compte = CompteBancaire("Léa", 1000)
    print(compte.retrait_possible)
    compte.solde = 120
    print(compte.retrait_possible)
    try:
        compte.retrait_possible = 5000
    except AttributeError:
        print("lecture seule")


def demo_b015_deleter():
    """Le deleter : clôturer le compte seulement s'il est vide."""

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

        @solde.deleter
        def solde(self):
            if self._solde != 0:
                raise ValueError("compte non vide")
            del self._solde

    compte = CompteBancaire("Léa", 20)
    try:
        del compte.solde
    except ValueError as e:
        print("Refusé :", e)
    compte.solde -= 20
    del compte.solde
    print(hasattr(compte, "solde"))


def demo_b016_v1_contre_v2():
    """La promesse tenue : même code appelant, comportements différents."""

    class CompteV1:
        def __init__(self, solde):
            self.solde = solde

    class CompteV2:
        def __init__(self, solde):
            self.solde = solde
        @property
        def solde(self):
            return self._solde
        @solde.setter
        def solde(self, valeur):
            if valeur < 0:
                raise ValueError("solde négatif")
            self._solde = valeur

    def payer(compte, montant):
        # Le « code existant » : il ignore qu'une propriété existe.
        compte.solde = compte.solde - montant
        return compte.solde

    for Classe in (CompteV1, CompteV2):
        c = Classe(100)
        print(Classe.__name__, payer(c, 40))
        try:
            payer(c, 500)
            print("  accepté :", c.solde)
        except ValueError:
            print("  refusé, solde :", c.solde)


def lancer():
    titre_partie("PARTIE 2 - @property, setter, deleter et invariants")
    demontrer("b008", "@property seul : un attribut calculé en lecture seule",
              demo_b008_propriete_lecture,
              ("125.5", "<class 'property'>",
               "écriture refusée : AttributeError",
               "{'titulaire': 'Inès', '_centimes': 12550}"))
    demontrer("b009", "Le setter : valider avant de ranger",
              demo_b009_setter,
              ("40", "refusé : -1", "refusé : -250", "40",
               "{'titulaire': 'Inès', '_solde': 40}"))
    demontrer("b010", "Le piège : __init__ passe par la fenêtre",
              demo_b010_fenetre_ouverte, ("-500",))
    demontrer("b011", "La réparation d'un caractère dans __init__",
              demo_b011_reparation_un_caractere,
              ("ValueError : solde négatif interdit",))
    demontrer("b013", "deposer et retirer passent par la barrière",
              demo_b013_deposer_retirer,
              ("70", "Refusé : solde négatif interdit", "70",
               "Dépôt refusé : solde négatif interdit"))
    demontrer("b014", "Une propriété calculée : retrait_possible",
              demo_b014_propriete_calculee, ("300", "120", "lecture seule"))
    demontrer("b015", "Le deleter : clôturer un compte vide",
              demo_b015_deleter, ("Refusé : compte non vide", "False"))
    demontrer("b016", "CompteV1 contre CompteV2 : même syntaxe appelante",
              demo_b016_v1_contre_v2,
              ("CompteV1 60", "  accepté : -440",
               "CompteV2 60", "  refusé, solde : 60"))
