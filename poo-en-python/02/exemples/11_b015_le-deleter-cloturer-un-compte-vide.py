# Exemple 11 — Le deleter : clôturer un compte vide
# Sortie attendue :
# Refusé : compte non vide
# False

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
