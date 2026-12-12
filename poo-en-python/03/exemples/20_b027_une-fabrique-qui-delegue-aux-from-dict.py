# Exemple 20 — Une fabrique qui délègue aux from_dict
# Sortie attendue :
# Carre 3

class Cercle:
    def __init__(self, rayon):
        self.rayon = rayon

    @classmethod
    def from_dict(cls, d):
        return cls(d["rayon"])

class Carre:
    def __init__(self, cote):
        self.cote = cote

    @classmethod
    def from_dict(cls, d):
        return cls(d["cote"])

FORMES = {"cercle": Cercle, "carre": Carre}

def charger_forme(d):
    classe = FORMES[d["type"]]
    return classe.from_dict(d)

f = charger_forme({"type": "carre", "cote": 3})
print(type(f).__name__, f.cote)
