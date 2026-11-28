# Exemple 7 — Classe et instance : deux objets reliés
# Sortie attendue :
# True
# False
# True

class Joueur:
    pass

alice = Joueur()
print(alice.__class__ is Joueur)
print(alice is Joueur)
print(isinstance(alice, Joueur))
