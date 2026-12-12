# Exemple 2 — Plusieurs portes, un seul gardien
# Sortie attendue :
# 15
# 7

class Date:
    def __init__(self, annee, mois, jour):
        if not 1 <= mois <= 12:
            raise ValueError("mois invalide")
        self.annee, self.mois, self.jour = annee, mois, jour

    @classmethod
    def from_iso(cls, texte):
        return cls(*map(int, texte.split("-")))

    @classmethod
    def from_tuple(cls, t):
        return cls(*t)

print(Date.from_iso("2024-03-15").jour)
print(Date.from_tuple((2024, 7, 1)).mois)
