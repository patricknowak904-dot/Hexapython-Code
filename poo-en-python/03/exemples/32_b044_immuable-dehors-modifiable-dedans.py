# Exemple 32 — Immuable dehors, modifiable dedans
# Sortie attendue :
# ('Crêpe', ['farine', 'lait', 'sucre'])
# unhashable type: 'list'
# True True

class Recette(tuple):
    __slots__ = ()

    def __new__(cls, nom, ingredients):
        return super().__new__(cls, (nom, ingredients))

r = Recette("Crêpe", ["farine", "lait"])
r[1].append("sucre")
print(r)
try:
    hash(r)
except TypeError as err:
    print(err)

class RecetteFigee(tuple):
    __slots__ = ()

    def __new__(cls, nom, ingredients):
        figes = tuple(ingredients)
        return super().__new__(cls, (nom, figes))

a = RecetteFigee("Crêpe", ["farine", "lait"])
b = RecetteFigee("Crêpe", ("farine", "lait"))
print(hash(a) == hash(b), a == b)
