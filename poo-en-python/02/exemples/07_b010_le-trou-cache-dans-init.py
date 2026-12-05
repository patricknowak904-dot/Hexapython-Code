# Exemple 7 — Le trou caché dans __init__
# Sortie attendue :
# -500

class CompteBancaire:
    def __init__(self, titulaire, solde=0):
        self.titulaire = titulaire
        self._solde = solde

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
