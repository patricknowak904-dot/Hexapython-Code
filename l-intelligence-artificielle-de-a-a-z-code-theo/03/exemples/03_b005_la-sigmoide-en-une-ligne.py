# Exemple 3 — La sigmoïde en une ligne
# Sortie attendue :
# -10 0.0
# -2 0.1192
# 0 0.5
# 2 0.8808
# 10 1.0

import math

def sigmoide(z):
    return 1 / (1 + math.exp(-z))

for z in [-10, -2, 0, 2, 10]:
    print(z, round(sigmoide(z), 4))
