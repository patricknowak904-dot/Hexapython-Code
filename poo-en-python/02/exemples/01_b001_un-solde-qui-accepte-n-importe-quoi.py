# Exemple 1 — Un solde qui accepte n'importe quoi
# Sortie attendue :
# -150

class CompteBancaire:
    def __init__(self, titulaire, solde):
        self.titulaire = titulaire
        self.solde = solde

compte = CompteBancaire("Inès", 100)
compte.solde = compte.solde - 250
print(compte.solde)
