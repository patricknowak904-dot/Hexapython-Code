# Exemple 16 — Le bug de l'épée, décortiqué
# Sortie attendue :
# ['épée']
# {}
# True

class Joueur:
    inventaire = []

alice = Joueur()
bob = Joueur()
alice.inventaire.append("épée")
print(bob.inventaire)
print(alice.__dict__)
print(alice.inventaire is Joueur.inventaire)
