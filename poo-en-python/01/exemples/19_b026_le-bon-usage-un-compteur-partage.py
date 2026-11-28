# Exemple 19 — Le bon usage : un compteur partagé
# Sortie attendue :
# 3

class Joueur:
    nombre = 0

    def __init__(self, nom):
        self.nom = nom
        Joueur.nombre += 1

Joueur("Alice")
Joueur("Bob")
Joueur("Chloé")
print(Joueur.nombre)
