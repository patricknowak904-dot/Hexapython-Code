# Exemple 18 — La correction : une liste par instance
# Sortie attendue :
# ['épée']
# []
# {'nom': 'Alice', 'inventaire': ['épée']}

class Joueur:
    def __init__(self, nom):
        self.nom = nom
        self.inventaire = []

alice = Joueur("Alice")
bob = Joueur("Bob")
alice.inventaire.append("épée")
print(alice.inventaire)
print(bob.inventaire)
print(alice.__dict__)
