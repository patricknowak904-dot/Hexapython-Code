"""La version finale du compte (bloc b031) : tous les outils réunis.

- solde      : propriété validée, stockée dans _solde (détail interne)
- __plafond  : double tiret bas, car CompteBancaire est faite pour être héritée
- Livret     : définit son propre __plafond (de dépôt) sans rien casser

Invariant de classe : le solde est toujours supérieur ou égal à zéro.
Il est garanti à un seul endroit : le setter de la propriété solde.
"""


class CompteBancaire:
    def __init__(self, solde=0):
        self.__plafond = 500  # plafond de retrait (devient _CompteBancaire__plafond)
        self.solde = solde    # passe par le setter, même à la naissance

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
        # Pas de test sur le solde ici : le setter est le seul gardien.
        self.solde -= montant


class Livret(CompteBancaire):
    def __init__(self, solde=0):
        super().__init__(solde)
        self.__plafond = 22950  # plafond de dépôt (devient _Livret__plafond)

    def deposer(self, montant):
        if self.solde + montant > self.__plafond:
            raise ValueError("plafond du livret atteint")
        self.solde += montant
