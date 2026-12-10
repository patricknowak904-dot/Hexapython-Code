# Exemple 11 — L'encodage one-hot à la main
# Sortie attendue :
# ['C', 'Q', 'S']
# S [0, 0, 1]
# C [1, 0, 0]
# Q [0, 1, 0]
# S [0, 0, 1]

ports = ["S", "C", "Q", "S"]
categories = sorted(set(ports))
print(categories)
for p in ports:
    ligne = [1 if p == c else 0 for c in categories]
    print(p, ligne)
