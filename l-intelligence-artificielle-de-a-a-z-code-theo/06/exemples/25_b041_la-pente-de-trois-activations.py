# Exemple 25 — La pente de trois activations
# Sortie attendue :
# z marche sigmoide relu
# -2 0.0 0.105 0.0
# -0.5 0.0 0.235 0.0
# 0.5 0.0 0.235 1.0
# 2 0.0 0.105 1.0

import math

def marche(z):
    return 1 if z > 0 else 0

def sigmoide(z):
    return 1 / (1 + math.exp(-z))

def relu(z):
    return max(0, z)

def pente(f, z, h=0.001):
    return round((f(z + h) - f(z - h)) / (2 * h), 3)

print("z", "marche", "sigmoide", "relu")
for z in [-2, -0.5, 0.5, 2]:
    print(z, pente(marche, z), pente(sigmoide, z),
          pente(relu, z))
