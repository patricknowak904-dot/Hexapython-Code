# Exemple 6 — Le setter qui valide le solde
# Sortie attendue :
# 40
# refusé : -1
# refusé : -250
# 40
# {'titulaire': 'Inès', '_solde': 40}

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
            raise ValueError(f"refusé : {valeur}")
        self._solde = valeur

compte = CompteBancaire("Inès", 100)
compte.solde = 40
print(compte.solde)
for essai in (-1, -250):
    try:
        compte.solde = essai
    except ValueError as erreur:
        print(erreur)
print(compte.solde)
print(compte.__dict__)
