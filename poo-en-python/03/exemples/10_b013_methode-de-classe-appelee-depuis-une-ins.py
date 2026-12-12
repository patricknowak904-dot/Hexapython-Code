# Exemple 10 — Méthode de classe appelée depuis une instance
# Sortie attendue :
# Date
# Date

class Date:
    def __init__(self, annee, mois, jour):
        self.annee = annee
        self.mois = mois
        self.jour = jour

    @classmethod
    def qui_suis_je(cls):
        return cls.__name__

d = Date(2024, 3, 15)
print(Date.qui_suis_je())
print(d.qui_suis_je())
