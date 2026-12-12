# Exemple 30 — Correction : Couleur et ses trois naissances
# Sortie attendue :
# (255, 128, 0) True True
# 255 1
# composante hors bornes : 306

class Couleur(tuple):
    __slots__ = ()

    def __new__(cls, r, g, b):
        for v in (r, g, b):
            if not 0 <= v <= 255:
                msg = f"composante hors bornes : {v}"
                raise ValueError(msg)
        return super().__new__(cls, (r, g, b))

    @classmethod
    def from_hex(cls, texte):
        texte = texte.lstrip("#")
        r, g, b = (int(texte[i:i + 2], 16)
                   for i in (0, 2, 4))
        return cls(r, g, b)

    @classmethod
    def from_floats(cls, r, g, b):
        return cls(*(round(v * 255) for v in (r, g, b)))

    @property
    def rouge(self):
        return self[0]

c1 = Couleur(255, 128, 0)
c2 = Couleur.from_hex("#ff8000")
c3 = Couleur.from_floats(1.0, 0.5, 0.0)
print(c1, c2 == c1, c3 == c1)
print(c1.rouge, len({c1, c2, c3}))
try:
    Couleur.from_floats(1.2, 0.0, 0.0)
except ValueError as e:
    print(e)
