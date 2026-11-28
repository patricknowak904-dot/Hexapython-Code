# Exemple 12 — L'affectation écrit dans l'instance
# Sortie attendue :
# 50 100
# {'nom': 'Alice', 'pv': 50}
# {'nom': 'Bob'}
# 50 120
# 120

class Joueur:
    pv = 100
    def __init__(self, nom):
        self.nom = nom

alice = Joueur("Alice")
bob = Joueur("Bob")
alice.pv = 50
print(alice.pv, bob.pv)
print(alice.__dict__)
print(bob.__dict__)
Joueur.pv = 120
print(alice.pv, bob.pv)
del alice.pv
print(alice.pv)
