# Exemple 26 — Constructeur alternatif et copie modifiée
# Sortie attendue :
# (2024, 3, 14) (2024, 3, 20)
# False

class Date(tuple):
    __slots__ = ()

    def __new__(cls, annee, mois, jour):
        if not 1 <= mois <= 12:
            raise ValueError(f"mois invalide : {mois}")
        return super().__new__(cls, (annee, mois, jour))

    @classmethod
    def from_iso(cls, texte):
        a, m, j = (int(x) for x in texte.split("-"))
        return cls(a, m, j)

    def avec_jour(self, jour):
        return type(self)(self[0], self[1], jour)

d = Date.from_iso("2024-03-14")
d2 = d.avec_jour(20)
print(d, d2)
print(d is d2)
