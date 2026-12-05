# Exemple 10 — Une propriété calculée, en lecture seule
# Sortie attendue :
# 300
# 120
# lecture seule

class CompteBancaire:
    PLAFOND_JOUR = 300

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

    @property
    def retrait_possible(self):
        return min(self.solde, self.PLAFOND_JOUR)

compte = CompteBancaire("Léa", 1000)
print(compte.retrait_possible)
compte.solde = 120
print(compte.retrait_possible)
try:
    compte.retrait_possible = 5000
except AttributeError:
    print("lecture seule")
