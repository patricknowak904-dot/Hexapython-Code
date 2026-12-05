# Exemple 16 — Deux tirets bas : le nom change
# Sortie attendue :
# Refusé : 'CompteBancaire' object has no attribute '__solde'
# {'_CompteBancaire__solde': 100}

class CompteBancaire:
    def __init__(self, solde):
        self.__solde = solde

compte = CompteBancaire(100)
try:
    print(compte.__solde)
except AttributeError as erreur:
    print("Refusé :", erreur)
print(compte.__dict__)
