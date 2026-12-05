# Exemple 5 — @property : un attribut calculé
# Sortie attendue :
# 125.5
# <class 'property'>

class CompteBancaire:
    def __init__(self, titulaire, centimes):
        self.titulaire = titulaire
        self._centimes = centimes

    @property
    def solde(self):
        return self._centimes / 100

compte = CompteBancaire("Inès", 12550)
print(compte.solde)
print(type(CompteBancaire.__dict__["solde"]))
