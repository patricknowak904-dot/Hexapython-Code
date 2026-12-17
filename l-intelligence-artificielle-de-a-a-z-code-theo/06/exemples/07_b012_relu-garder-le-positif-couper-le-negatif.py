# Exemple 7 — ReLU : garder le positif, couper le négatif
# Sortie attendue :
# -3 -> 0 | pente 0
# -0.5 -> 0 | pente 0
# 0 -> 0 | pente 0
# 0.5 -> 0.5 | pente 1
# 2 -> 2 | pente 1
# 10 -> 10 | pente 1

def relu(z):
    return max(0, z)

def pente(z):
    return 1 if z > 0 else 0

for z in [-3, -0.5, 0, 0.5, 2, 10]:
    print(z, "->", relu(z), "| pente", pente(z))
