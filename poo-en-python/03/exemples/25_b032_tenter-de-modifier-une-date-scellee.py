# Exemple 25 — Tenter de modifier une date scellée
# Erreur attendue : TypeError: 'Date' object does not support item assignment

class Date(tuple):
    __slots__ = ()

    def __new__(cls, annee, mois, jour):
        return super().__new__(cls, (annee, mois, jour))

d = Date(2024, 3, 14)
print(d)
d[2] = 45
