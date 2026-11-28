# Exemple 20 — Le piège du self.nombre += 1
# Sortie attendue :
# 0
# 1 1
# {'nom': 'Alice', 'nombre': 1}

class Joueur:
    nombre = 0

    def __init__(self, nom):
        self.nom = nom
        self.nombre += 1

alice = Joueur("Alice")
bob = Joueur("Bob")
print(Joueur.nombre)
print(alice.nombre, bob.nombre)
print(alice.__dict__)
