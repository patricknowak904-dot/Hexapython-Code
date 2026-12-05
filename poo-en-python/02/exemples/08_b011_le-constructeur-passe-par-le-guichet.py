# Exemple 8 — Le constructeur passe par le guichet
# Erreur attendue : ValueError: solde négatif interdit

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

compte = CompteBancaire("Léa", -500)
