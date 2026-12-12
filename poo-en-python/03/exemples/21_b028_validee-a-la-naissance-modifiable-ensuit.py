# Exemple 21 — Validée à la naissance, modifiable ensuite
# Sortie attendue :
# 13

class Date:
    def __init__(self, annee, mois, jour):
        if not 1 <= mois <= 12:
            raise ValueError(f"mois invalide : {mois}")
        self.annee, self.mois, self.jour = annee, mois, jour

d = Date(2024, 7, 14)
d.mois = 13
print(d.mois)
