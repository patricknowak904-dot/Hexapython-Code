# Exemple 14 — Un seul tiret bas : une convention
# Sortie attendue :
# -500

class CompteBancaire:
    def __init__(self, solde):
        self._solde = solde

    @property
    def solde(self):
        return self._solde

compte = CompteBancaire(100)
compte._solde = -500
print(compte.solde)
