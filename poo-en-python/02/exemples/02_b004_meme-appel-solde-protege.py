# Exemple 2 — Même appel, solde protégé
# Erreur attendue : ValueError: solde négatif interdit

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
compte.solde = compte.solde - 250
