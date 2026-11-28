# Exemple 21 — Le compteur réparé
# Sortie attendue :
# 3
# 3
# False

class Joueur:
    nombre = 0

    def __init__(self, nom):
        self.nom = nom
        Joueur.nombre += 1

alice = Joueur("Alice")
bob = Joueur("Bob")
chloe = Joueur("Chloé")
print(Joueur.nombre)
print(alice.nombre)
print("nombre" in alice.__dict__)
