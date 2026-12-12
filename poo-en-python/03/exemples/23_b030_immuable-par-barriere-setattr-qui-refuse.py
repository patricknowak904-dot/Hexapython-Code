# Exemple 23 — Immuable par barrière : __setattr__ qui refuse
# Erreur attendue : AttributeError: Date est immuable : jour

class Date:
    __slots__ = ("annee", "mois", "jour")

    def __init__(self, annee, mois, jour):
        object.__setattr__(self, "annee", annee)
        object.__setattr__(self, "mois", mois)
        object.__setattr__(self, "jour", jour)

    def __setattr__(self, nom, valeur):
        raise AttributeError(f"Date est immuable : {nom}")

d = Date(2024, 3, 14)
print(d.jour)
d.jour = 45
