# Exemple 23 — Ce que cache un simple -=
# Sortie attendue :
# écriture 100
# lecture
# écriture 70
# 70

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
