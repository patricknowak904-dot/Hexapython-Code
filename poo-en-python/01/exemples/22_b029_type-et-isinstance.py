# Exemple 22 — type() et isinstance()
# Sortie attendue :
# <class '__main__.Joueur'>
# True
# True
# True
# False
# True

class Joueur:
    def __init__(self, nom):
        self.nom = nom

alice = Joueur("Alice")
print(type(alice))
print(type(alice) is Joueur)
print(isinstance(alice, Joueur))
print(isinstance(alice, object))
print(type(alice) is object)
print(isinstance(42, (int, str)))
