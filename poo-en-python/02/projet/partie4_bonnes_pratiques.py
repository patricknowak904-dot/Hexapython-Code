"""Partie 4 : pièges et bonnes pratiques (blocs b029, b030, b033, b034)."""

from outils import demontrer, titre_partie


def demo_b029_recursion_infinie():
    """Le piège du vendredi soir : le setter s'appelle lui-même."""

    class Compte:
        def __init__(self, solde):
            self.solde = solde

        @property
        def solde(self):
            return self._solde

        @solde.setter
        def solde(self, valeur):
            if valeur < 0:
                raise ValueError("solde négatif")
            self.solde = valeur  # oups : devrait être self._solde

    try:
        Compte(100)
    except RecursionError as e:
        print(type(e).__name__)


def demo_b030_propriete_ou_methode():
    """Une propriété se lit comme un cadran ; une action prend des parenthèses."""

    class CompteBancaire:
        def __init__(self, solde, taux):
            self._solde = solde
            self.taux = taux
            self._operations = ["ouverture"]

        @property
        def solde(self):
            return self._solde

        @property
        def interets(self):
            # Rapide, sans effet de bord, même résultat à chaque lecture.
            return round(self._solde * self.taux, 2)

        def telecharger_releve(self):
            # Une action (simulée ici, sans réseau) : elle modifie l'état,
            # donc c'est une vraie méthode, avec des parenthèses.
            self._operations.append("relevé téléchargé")
            return f"Relevé : solde {self._solde} euros, {len(self._operations)} opérations"

    compte = CompteBancaire(1000, 0.03)
    print("solde :", compte.solde)              # on lit
    print("intérêts :", compte.interets)
    print("intérêts :", compte.interets)        # toujours la même valeur
    print(compte.telecharger_releve())          # on agit


def demo_b033_moins_egal_decompose():
    """Un -= déclenche une lecture (getter) puis une écriture (setter)."""

    class Compte:
        def __init__(self, solde):
            self.solde = solde

        @property
        def solde(self):
            print("lecture")
            return self._solde

        @solde.setter
        def solde(self, valeur):
            print("écriture", valeur)
            if valeur < 0:
                raise ValueError("solde négatif")
            self._solde = valeur

    c = Compte(100)
    c.solde -= 30
    print(c._solde)


def demo_b034_lecture_seule():
    """Une propriété sans setter : le numéro de compte ne bouge plus."""

    class CompteBancaire:
        def __init__(self, numero):
            self._numero = numero

        @property
        def numero(self):
            return self._numero

    c = CompteBancaire("FR-001")
    print(c.numero)
    try:
        c.numero = "FR-999"
    except AttributeError as e:
        print(type(e).__name__)
    print(c.numero)


def lancer():
    titre_partie("PARTIE 4 - Pièges et bonnes pratiques")
    demontrer("b029", "Le setter qui s'appelle lui-même",
              demo_b029_recursion_infinie, ("RecursionError",))
    demontrer("b030", "Propriété (on lit) ou méthode (on agit) ?",
              demo_b030_propriete_ou_methode,
              ("solde : 1000", "intérêts : 30.0", "intérêts : 30.0",
               "Relevé : solde 1000 euros, 2 opérations"))
    demontrer("b033", "Le -= décomposé en lecture puis écriture",
              demo_b033_moins_egal_decompose,
              ("écriture 100", "lecture", "écriture 70", "70"))
    demontrer("b034", "Une propriété sans setter : lecture seule",
              demo_b034_lecture_seule, ("FR-001", "AttributeError", "FR-001"))
