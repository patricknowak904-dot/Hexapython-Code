# Exemple 12 — Même code appelant, deux comportements
# Sortie attendue :
# CompteV1 60
#   accepté : -440
# CompteV2 60
#   refusé, solde : 60

class CompteV1:
    def __init__(self, solde):
        self.solde = solde

class CompteV2:
    def __init__(self, solde):
        self.solde = solde
    @property
    def solde(self):
        return self._solde
    @solde.setter
    def solde(self, valeur):
        if valeur < 0:
            raise ValueError("solde négatif")
        self._solde = valeur

def payer(compte, montant):
    compte.solde = compte.solde - montant
    return compte.solde

for Classe in (CompteV1, CompteV2):
    c = Classe(100)
    print(Classe.__name__, payer(c, 40))
    try:
        payer(c, 500)
        print("  accepté :", c.solde)
    except ValueError:
        print("  refusé, solde :", c.solde)
