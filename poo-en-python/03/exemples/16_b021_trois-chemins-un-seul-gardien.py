# Exemple 16 — Trois chemins, un seul gardien
# Sortie attendue :
# refusé : mois invalide : 13
# refusé : mois invalide : 13
# refusé : mois invalide : 13

class Date:
    def __init__(self, annee, mois, jour):
        if not 1 <= mois <= 12:
            raise ValueError(f"mois invalide : {mois}")
        self.annee, self.mois, self.jour = annee, mois, jour

    @classmethod
    def from_iso(cls, texte):
        a, m, j = texte.split("-")
        return cls(int(a), int(m), int(j))

    @classmethod
    def from_tuple(cls, t):
        return cls(*t)

for essai in (lambda: Date(2024, 13, 1),
              lambda: Date.from_iso("2024-13-01"),
              lambda: Date.from_tuple((2024, 13, 1))):
    try:
        essai()
    except ValueError as e:
        print("refusé :", e)
