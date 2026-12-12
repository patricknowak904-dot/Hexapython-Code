"""[b020] La Date complète : un seul gardien (__init__), quatre portes en plus.

Ce module est réutilisable : importez Date et fabriquez vos dates
depuis le format qui vous arrange.
"""

import calendar


class Date:
    """Date validée à la naissance, constructible de cinq façons."""

    def __init__(self, annee, mois, jour):
        # Le SEUL endroit où l'on vérifie quelque chose.
        if not 1 <= mois <= 12:
            raise ValueError(f"mois invalide : {mois}")
        # calendar connaît la longueur de chaque mois, années bissextiles comprises.
        dernier = calendar.monthrange(annee, mois)[1]
        if not 1 <= jour <= dernier:
            raise ValueError(f"jour invalide : {jour}")
        self.annee, self.mois, self.jour = annee, mois, jour

    # --- Constructeurs alternatifs : ils traduisent, ils ne vérifient rien. ---

    @classmethod
    def from_iso(cls, texte):
        """'2024-07-14' -> Date(2024, 7, 14)"""
        a, m, j = texte.split("-")
        return cls(int(a), int(m), int(j))

    @classmethod
    def from_fr(cls, texte):
        """'14/07/2024' -> Date(2024, 7, 14)"""
        j, m, a = texte.split("/")
        return cls(int(a), int(m), int(j))

    @classmethod
    def from_tuple(cls, t):
        """(2024, 7, 14) -> Date(2024, 7, 14)"""
        return cls(*t)

    @classmethod
    def from_dict(cls, d):
        """{'annee': 2024, 'mois': 7, 'jour': 14} -> Date(2024, 7, 14)"""
        return cls(d["annee"], d["mois"], d["jour"])

    # --- Méthodes d'instance ---

    def iso(self):
        return f"{self.annee}-{self.mois:02d}-{self.jour:02d}"

    def __repr__(self):
        return f"Date({self.annee}, {self.mois}, {self.jour})"
