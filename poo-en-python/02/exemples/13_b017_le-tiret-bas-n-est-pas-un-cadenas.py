# Exemple 13 — Le tiret bas n'est pas un cadenas
# Sortie attendue :
# -1000
# {'titulaire': 'Léa', '_solde': -1000}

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

compte = CompteBancaire("Léa", 100)
compte._solde = -1000
print(compte.solde)
print(compte.__dict__)
