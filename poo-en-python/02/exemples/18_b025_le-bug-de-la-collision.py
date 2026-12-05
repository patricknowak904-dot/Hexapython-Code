# Exemple 18 — Le bug de la collision
# Sortie attendue :
# False
# {'_solde': 500, '_plafond': 3}

class CompteBancaire:
    def __init__(self, solde):
        self._solde = solde
        self._plafond = 1000  # euros par retrait

    def peut_retirer(self, montant):
        return montant <= self._plafond

class CompteJeune(CompteBancaire):
    def __init__(self, solde):
        super().__init__(solde)
        self._plafond = 3  # retraits par mois

compte = CompteJeune(500)
print(compte.peut_retirer(50))
print(compte.__dict__)
