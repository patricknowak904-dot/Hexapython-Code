# Exemple 20 — Le setter qui s'appelle lui-même
# Sortie attendue :
# RecursionError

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
        self.solde = valeur  # oups


try:
    Compte(100)
except RecursionError as e:
    print(type(e).__name__)
