# Exemple 8 — Deux dictionnaires, deux espaces de noms
# Sortie attendue :
# {'nom': 'Alice'}
# ['jeu', 'saluer']
# False

class Joueur:
    jeu = "Donjon"
    def __init__(self, nom):
        self.nom = nom
    def saluer(self):
        return "Salut, " + self.nom

alice = Joueur("Alice")
print(alice.__dict__)
noms = [k for k in Joueur.__dict__
        if not k.startswith("__")]
print(noms)
print("nom" in Joueur.__dict__)
