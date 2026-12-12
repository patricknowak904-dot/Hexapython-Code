# Exemple 13 — Deux portes d'entrée, une seule validation
# Erreur attendue : ValueError: mois invalide : 13

class Date:
    def __init__(self, annee, mois, jour):
        if not 1 <= mois <= 12:
            raise ValueError(f"mois invalide : {mois}")
        self.annee, self.mois, self.jour = annee, mois, jour

    @classmethod
    def from_iso(cls, texte):
        a, m, j = (int(x) for x in texte.split("-"))
        return cls(a, m, j)

    @classmethod
    def from_tuple(cls, t):
        return cls(*t)

print(Date.from_tuple((2024, 3, 15)).mois)
Date.from_iso("2024-13-01")
