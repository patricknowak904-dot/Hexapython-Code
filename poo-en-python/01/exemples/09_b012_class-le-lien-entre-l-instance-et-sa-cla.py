# Exemple 9 — __class__ : le lien entre l'instance et sa classe
# Sortie attendue :
# Joueur
# True
# Donjon
# False

class Joueur:
    jeu = "Donjon"
    def __init__(self, nom):
        self.nom = nom

alice = Joueur("Alice")
print(alice.__class__.__name__)
print(alice.__class__ is Joueur)
print(alice.jeu)
print("jeu" in alice.__dict__)
