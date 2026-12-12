# Exemple 7 — @classmethod : la classe en premier argument
# Sortie attendue :
# 2024 3 15
# Date

class Date:
    def __init__(self, annee, mois, jour):
        self.annee = annee
        self.mois = mois
        self.jour = jour

    @classmethod
    def from_iso(cls, texte):
        a, m, j = texte.split("-")
        return cls(int(a), int(m), int(j))

d = Date.from_iso("2024-03-15")
print(d.annee, d.mois, d.jour)
print(type(d).__name__)
