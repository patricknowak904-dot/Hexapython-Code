# Exemple 5 — Régression + sigmoïde = probabilité
# Sortie attendue :
# 0 -> 0.083
# 3 -> 0.500
# 8 -> 0.982
# 15 -> 1.000

import math

def sigmoide(z):
    return 1 / (1 + math.exp(-z))

def proba_spam(n_exclamations):
    z = 0.8 * n_exclamations - 2.4
    return sigmoide(z)

for n in [0, 3, 8, 15]:
    print(n, "->", f"{proba_spam(n):.3f}")
