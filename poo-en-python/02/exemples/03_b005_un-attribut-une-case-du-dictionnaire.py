# Exemple 3 — Un attribut, une case du dictionnaire
# Sortie attendue :
# {'titulaire': 'Inès', 'solde': -9999}

class CompteBancaire:
    def __init__(self, titulaire, solde):
        self.titulaire = titulaire
        self.solde = solde

compte = CompteBancaire("Inès", 100)
compte.solde = -9999
print(compte.__dict__)
