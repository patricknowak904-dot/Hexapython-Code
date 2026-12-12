# Exemple 28 — Partager une date sans risque
# Sortie attendue :
# (2024, 3, 14)
# (2024, 3, 16)
# bureau fermé

class Date(tuple):
    __slots__ = ()

    def __new__(cls, a, m, j):
        return super().__new__(cls, (a, m, j))

    def decaler(self, jours):
        a, m, j = self
        return type(self)(a, m, j + jours)

reunion = Date(2024, 3, 14)
agenda_alice = {"réunion": reunion}
agenda_bob = {"réunion": reunion}
agenda_bob["réunion"] = reunion.decaler(2)
print(agenda_alice["réunion"])
print(agenda_bob["réunion"])
vacances = {reunion: "bureau fermé"}
print(vacances[Date(2024, 3, 14)])
