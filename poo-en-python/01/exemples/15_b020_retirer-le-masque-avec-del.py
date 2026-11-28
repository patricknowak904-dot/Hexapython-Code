# Exemple 15 — Retirer le masque avec del
# Sortie attendue :
# 80
# 100
# {}

class Joueur:
    pv = 100

alice = Joueur()
alice.pv = 80
print(alice.pv)
del alice.pv
print(alice.pv)
print(alice.__dict__)
