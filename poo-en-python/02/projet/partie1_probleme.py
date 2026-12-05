"""Partie 1 : le problème (blocs b001 à b007).

Un attribut public accepte n'importe quelle valeur. On montre le problème,
puis la version protégée par une propriété, sans changer le code appelant.
"""

from outils import demontrer, titre_partie


def demo_b001_solde_negatif_accepte():
    """Version naïve : Python accepte un solde négatif sans broncher."""

    class CompteBancaire:
        def __init__(self, titulaire, solde):
            self.titulaire = titulaire
            self.solde = solde

    compte = CompteBancaire("Inès", 100)
    compte.solde = compte.solde - 250
    print(compte.solde)


def demo_b004_version_protegee():
    """Même code appelant, mais la classe refuse le solde négatif."""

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
                raise ValueError("solde négatif interdit")
            self._solde = valeur

    compte = CompteBancaire("Inès", 100)
    # La ligne de b001, mot pour mot. Dans la vidéo, l'exception s'affiche
    # en rouge ; ici on l'attrape pour que le programme continue.
    try:
        compte.solde = compte.solde - 250
    except ValueError as erreur:
        print("ValueError :", erreur)
    print("solde inchangé :", compte.solde)


def demo_b005_dictionnaire_instance():
    """Un attribut d'instance n'est qu'une entrée dans __dict__."""

    class CompteBancaire:
        def __init__(self, titulaire, solde):
            self.titulaire = titulaire
            self.solde = solde

    compte = CompteBancaire("Inès", 100)
    compte.solde = -9999
    print(compte.__dict__)


def demo_b007_distributeur():
    """La fente ne change pas, le lecteur de pièces (setter) trie derrière."""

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
                raise ValueError("solde négatif interdit")
            self._solde = valeur

    compte = CompteBancaire("Inès", 100)
    for piece in (50, -5, 80):
        try:
            compte.solde = piece  # passe par le setter
            print(f"{piece} accepté, solde = {compte.solde}")
        except ValueError as erreur:
            print(f"{piece} rejeté ({erreur}), solde = {compte.solde}")


def lancer():
    titre_partie("PARTIE 1 - Le problème : un registre ouvert à tous")
    demontrer("b001", "Un solde négatif accepté sans broncher",
              demo_b001_solde_negatif_accepte, ("-150",))
    demontrer("b004", "La version protégée : même code appelant, refus",
              demo_b004_version_protegee,
              ("ValueError : solde négatif interdit", "solde inchangé : 100"))
    demontrer("b005", "Écrire un attribut = remplacer une valeur de __dict__",
              demo_b005_dictionnaire_instance,
              ("{'titulaire': 'Inès', 'solde': -9999}",))
    demontrer("b007", "Le distributeur : même geste, pièces triées",
              demo_b007_distributeur,
              ("50 accepté, solde = 50",
               "-5 rejeté (solde négatif interdit), solde = 50",
               "80 accepté, solde = 80"))
