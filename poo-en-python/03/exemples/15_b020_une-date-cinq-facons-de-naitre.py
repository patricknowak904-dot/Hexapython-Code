# Exemple 15 — Une Date, cinq façons de naître
# Sortie attendue :
# {'2024-07-14'}

import calendar
class Date:
    def __init__(self, annee, mois, jour):
        if not 1 <= mois <= 12:
            raise ValueError(f"mois invalide : {mois}")
        dernier = calendar.monthrange(annee, mois)[1]
        if not 1 <= jour <= dernier:
            raise ValueError(f"jour invalide : {jour}")
        self.annee, self.mois, self.jour = annee, mois, jour

    @classmethod
    def from_iso(cls, texte):
        a, m, j = texte.split("-")
        return cls(int(a), int(m), int(j))

    @classmethod
    def from_fr(cls, texte):
        j, m, a = texte.split("/")
        return cls(int(a), int(m), int(j))

    @classmethod
    def from_tuple(cls, t):
        return cls(*t)

    @classmethod
    def from_dict(cls, d):
        return cls(d["annee"], d["mois"], d["jour"])

    def iso(self):
        return f"{self.annee}-{self.mois:02d}-{self.jour:02d}"

dates = [
    Date(2024, 7, 14),
    Date.from_iso("2024-07-14"),
    Date.from_fr("14/07/2024"),
    Date.from_tuple((2024, 7, 14)),
    Date.from_dict({"annee": 2024, "mois": 7, "jour": 14}),
]
print({d.iso() for d in dates})
