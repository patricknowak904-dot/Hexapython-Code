"""Le défi de l'épisode (blocs b035 à b037) : le Thermostat.

Invariant : la consigne reste toujours entre 5 et 30 degrés.
L'historique des consignes acceptées se lit, mais ne se modifie pas.
"""


class ThermostatNaif:
    """Version piégée : le getter renvoie la VRAIE liste interne."""

    def __init__(self, consigne):
        self._historique = []
        self.consigne = consigne

    @property
    def consigne(self):
        return self._consigne

    @consigne.setter
    def consigne(self, valeur):
        if not 5 <= valeur <= 30:
            raise ValueError(f"{valeur} hors de 5..30")
        self._consigne = valeur
        self._historique.append(valeur)

    @property
    def historique(self):
        return self._historique  # <- le piège : on rend la boîte elle-même


class Thermostat:
    """Solution : historique exposé sous forme de tuple (copie figée)."""

    def __init__(self, consigne):
        # L'ordre compte : la liste doit exister avant le premier appel au setter.
        self._historique = []
        self.consigne = consigne  # passe par le setter, même à la naissance

    @property
    def consigne(self):
        return self._consigne

    @consigne.setter
    def consigne(self, valeur):
        # Comparaison enchaînée : se lit comme en maths.
        if not 5 <= valeur <= 30:
            raise ValueError(f"{valeur} hors de 5..30")
        self._consigne = valeur
        self._historique.append(valeur)

    @property
    def historique(self):
        # Une copie figée : lisible, parcourable, mais sans append.
        return tuple(self._historique)
