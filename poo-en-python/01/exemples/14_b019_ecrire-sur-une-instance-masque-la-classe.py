# Exemple 14 — Écrire sur une instance masque la classe
# Sortie attendue :
# 80 100
# {'pv': 80}
# 100

class Joueur:
    pv = 100

alice = Joueur()
bob = Joueur()
alice.pv = 80
print(alice.pv, bob.pv)
print(alice.__dict__)
print(Joueur.pv)
