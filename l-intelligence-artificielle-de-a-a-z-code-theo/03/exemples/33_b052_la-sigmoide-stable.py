# Exemple 33 — La sigmoïde stable
# Sortie attendue :
# -1000 0.0
# -2 0.1192
# 0 0.5
# 2 0.8808
# 1000 1.0

import math

def sigmoide(z):
    if z >= 0:
        return 1 / (1 + math.exp(-z))
    e = math.exp(z)
    return e / (1 + e)

for score in [-1000, -2, 0, 2, 1000]:
    print(score, round(sigmoide(score), 4))
