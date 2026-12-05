# Exemple 17 — Le nom long reste accessible
# Sortie attendue :
# -500

class CompteBancaire:
    def __init__(self, solde):
        self.__solde = solde

    def lire(self):
        return self.__solde

compte = CompteBancaire(100)
compte._CompteBancaire__solde = -500
print(compte.lire())
