# Exemple 22 — La version finale : tout assemblé
# Sortie attendue :
# 200
# plafond de retrait dépassé
# solde négatif interdit

class CompteBancaire:
    def __init__(self, solde=0):
        self.__plafond = 500
        self.solde = solde

    @property
    def solde(self):
        return self._solde

    @solde.setter
    def solde(self, valeur):
        if valeur < 0:
            raise ValueError("solde négatif interdit")
        self._solde = valeur

    def retirer(self, montant):
        if montant > self.__plafond:
            raise ValueError("plafond de retrait dépassé")
        self.solde -= montant

class Livret(CompteBancaire):
    def __init__(self, solde=0):
        super().__init__(solde)
        self.__plafond = 22950

    def deposer(self, montant):
        if self.solde + montant > self.__plafond:
            raise ValueError("plafond du livret atteint")
        self.solde += montant

livret = Livret(100)
livret.deposer(400)
livret.retirer(300)
print(livret.solde)
for montant in (600, 250):
    try:
        livret.retirer(montant)
    except ValueError as e:
        print(e)
