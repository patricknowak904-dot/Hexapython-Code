# Exemple 27 — La fuite du __dict__ et son bouchon
# Sortie attendue :
# anniversaire
# True
# False

class DateFuyante(tuple):
    def __new__(cls, a, m, j):
        return super().__new__(cls, (a, m, j))

class DateEtanche(tuple):
    __slots__ = ()

    def __new__(cls, a, m, j):
        return super().__new__(cls, (a, m, j))

f = DateFuyante(2024, 3, 14)
f.note = "anniversaire"
print(f.note)
print(hasattr(f, "__dict__"))
print(hasattr(DateEtanche(2024, 3, 14), "__dict__"))
