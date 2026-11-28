# Exemple 2 — Remplacer au lieu d'ajouter
# Sortie attendue :
# ['bouclier']
# []

class Joueur:
    inventaire = []

alice = Joueur()
bob = Joueur()
alice.inventaire = ["bouclier"]
print(alice.inventaire)
print(bob.inventaire)
