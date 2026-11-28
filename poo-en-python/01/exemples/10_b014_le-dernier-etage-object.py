# Exemple 10 — Le dernier étage : object
# Sortie attendue :
# False
# False
# True
# (<class 'object'>,)

class Joueur:
    jeu = "Donjon"

alice = Joueur()
print("__repr__" in alice.__dict__)
print("__repr__" in Joueur.__dict__)
print("__repr__" in object.__dict__)
print(Joueur.__bases__)
