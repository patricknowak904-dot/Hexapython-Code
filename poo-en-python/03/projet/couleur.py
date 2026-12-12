"""Correction de l'exercice [b040] / [b041] : une Couleur immuable.

Règle de l'exercice : la validation vit dans __new__ et nulle part ailleurs.
Les constructeurs alternatifs se contentent de traduire puis d'appeler cls.
"""


class Couleur(tuple):
    """Couleur RVB immuable, chaque composante entre 0 et 255."""

    __slots__ = ()

    def __new__(cls, r, g, b):
        for v in (r, g, b):
            if not 0 <= v <= 255:
                msg = f"composante hors bornes : {v}"
                raise ValueError(msg)
        # Ne JAMAIS oublier le return (voir le piège du bloc [b042]).
        return super().__new__(cls, (r, g, b))

    @classmethod
    def from_hex(cls, texte):
        """'#ff8000' -> Couleur(255, 128, 0)"""
        texte = texte.lstrip("#")
        r, g, b = (int(texte[i:i + 2], 16)
                   for i in (0, 2, 4))
        return cls(r, g, b)

    @classmethod
    def from_floats(cls, r, g, b):
        """(1.0, 0.5, 0.0) -> Couleur(255, 128, 0)

        Détail d'arrondi : 0.5 * 255 = 127.5, et round() arrondit vers
        le nombre pair le plus proche, donc vers 128.
        """
        return cls(*(round(v * 255) for v in (r, g, b)))

    @property
    def rouge(self):
        return self[0]

    @property
    def vert(self):
        return self[1]

    @property
    def bleu(self):
        return self[2]

    def en_hex(self):
        """Le chemin inverse de from_hex."""
        return "#" + "".join(f"{v:02x}" for v in self)
