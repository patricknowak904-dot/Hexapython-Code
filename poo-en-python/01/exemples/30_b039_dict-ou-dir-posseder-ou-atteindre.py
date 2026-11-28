# Exemple 30 — __dict__ ou dir() : posséder ou atteindre
# Sortie attendue :
# ['nom']
# False True
# True
# True

class Joueur:
    jeu = "Donjon"

    def __init__(self, nom):
        self.nom = nom


alice = Joueur("Alice")
print(list(alice.__dict__))
print("jeu" in alice.__dict__, "jeu" in dir(alice))
print("__eq__" in dir(alice))
print(len(dir(alice)) > 20)
