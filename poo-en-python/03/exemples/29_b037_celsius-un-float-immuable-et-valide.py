# Exemple 29 — Celsius : un float immuable et validé
# Sortie attendue :
# 100.0 Celsius
# 101.0 float

class Celsius(float):
    __slots__ = ()

    def __new__(cls, valeur):
        if valeur < -273.15:
            raise ValueError("sous le zéro absolu")
        return super().__new__(cls, valeur)

    @classmethod
    def from_fahrenheit(cls, f):
        return cls((f - 32) * 5 / 9)

t = Celsius.from_fahrenheit(212)
print(t, type(t).__name__)
print(t + 1, type(t + 1).__name__)
