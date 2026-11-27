# Exemple 10 — La dérivée qui tient en trois mots
# Sortie attendue :
# pente mesurée : -0.3775
# p - y         : -0.3775

import math

def sigmoide(z):
    return 1 / (1 + math.exp(-z))

def perte(z, y):
    p = sigmoide(z)
    return -(y * math.log(p) + (1 - y) * math.log(1 - p))

z, y, h = 0.5, 1, 1e-6
pente = (perte(z + h, y) - perte(z - h, y)) / (2 * h)
print(f"pente mesurée : {pente:.4f}")
print(f"p - y         : {sigmoide(z) - y:.4f}")
