# Exemple 32 — Une poche grande ouverte
# Sortie attendue :
# -500
# {'nom': 'Alice', 'pv': -500}

class Joueur:
    def __init__(self, nom, pv):
        self.nom = nom
        self.pv = pv


alice = Joueur("Alice", 100)
alice.pv = -500
print(alice.pv)
print(alice.__dict__)
