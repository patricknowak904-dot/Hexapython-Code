# Exemple 9 — Toutes les méthodes passent par la barrière
# Sortie attendue :
# 70
# Refusé : solde négatif interdit
# 70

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

    def deposer(self, montant):
        self.solde += montant

    def retirer(self, montant):
        self.solde -= montant

compte = CompteBancaire("Léa", 100)
compte.retirer(30)
print(compte.solde)
try:
    compte.retirer(500)
except ValueError as e:
    print("Refusé :", e)
print(compte.solde)
