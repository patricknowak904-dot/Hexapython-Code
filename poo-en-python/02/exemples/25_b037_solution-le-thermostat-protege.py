# Exemple 25 — Solution : le thermostat protégé
# Sortie attendue :
# 45 hors de 5..30
# 21
# (19, 21)

class Thermostat:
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
        return tuple(self._historique)

t = Thermostat(19)
t.consigne = 21
try:
    t.consigne = 45
except ValueError as e:
    print(e)
print(t.consigne)
print(t.historique)
