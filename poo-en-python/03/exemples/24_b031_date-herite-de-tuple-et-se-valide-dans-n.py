# Exemple 24 — Date hérite de tuple et se valide dans __new__
# Sortie attendue :
# 2024 3 14
# True

class Date(tuple):
    __slots__ = ()

    def __new__(cls, annee, mois, jour):
        if not 1 <= mois <= 12:
            raise ValueError(f"mois invalide : {mois}")
        if not 1 <= jour <= 31:
            raise ValueError(f"jour invalide : {jour}")
        return super().__new__(cls, (annee, mois, jour))

    @property
    def annee(self):
        return self[0]

    @property
    def mois(self):
        return self[1]

    @property
    def jour(self):
        return self[2]

d = Date(2024, 3, 14)
print(d.annee, d.mois, d.jour)
print(isinstance(d, tuple))
