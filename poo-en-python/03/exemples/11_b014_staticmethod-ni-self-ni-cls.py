# Exemple 11 — @staticmethod : ni self, ni cls
# Sortie attendue :
# True
# False
# True

class Date:
    def __init__(self, annee, mois, jour):
        self.annee = annee
        self.mois = mois
        self.jour = jour

    @staticmethod
    def est_bissextile(annee):
        if annee % 400 == 0:
            return True
        return annee % 4 == 0 and annee % 100 != 0

print(Date.est_bissextile(2024))
print(Date.est_bissextile(1900))
print(Date(2000, 1, 1).est_bissextile(2000))
