# Exemple 24 — Le troisième étage : le parent
# Sortie attendue :
# Je suis Alice
# 100
# False
# True
# True
# False

class Personnage:
    pv = 100
    def se_presenter(self):
        return "Je suis " + self.nom

class Joueur(Personnage):
    jeu = "Donjon"
    def __init__(self, nom):
        self.nom = nom

alice = Joueur("Alice")
print(alice.se_presenter())
print(alice.pv)
print("pv" in Joueur.__dict__)
print("pv" in Personnage.__dict__)
print(isinstance(alice, Personnage))
print(type(alice) is Personnage)
