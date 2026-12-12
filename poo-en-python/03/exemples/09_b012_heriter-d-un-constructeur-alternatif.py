# Exemple 9 — Hériter d'un constructeur alternatif
# Sortie attendue :
# DateFR 15/03/2024
# Date
# False

class Date:
    def __init__(self, annee, mois, jour):
        self.annee, self.mois, self.jour = annee, mois, jour

    @classmethod
    def from_iso(cls, texte):
        a, m, j = (int(x) for x in texte.split("-"))
        return cls(a, m, j)

    @classmethod
    def from_iso_fige(cls, texte):
        a, m, j = (int(x) for x in texte.split("-"))
        return Date(a, m, j)

class DateFR(Date):
    def affiche(self):
        j, m = self.jour, self.mois
        return f"{j:02d}/{m:02d}/{self.annee}"

d1 = DateFR.from_iso("2024-03-15")
d2 = DateFR.from_iso_fige("2024-03-15")
print(type(d1).__name__, d1.affiche())
print(type(d2).__name__)
print(hasattr(d2, "affiche"))
