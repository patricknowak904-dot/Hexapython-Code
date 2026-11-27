# Exemple 9 — L'entropie croisée binaire
# Sortie attendue :
# y=1 p=0.8 perte=0.223
# y=0 p=0.3 perte=0.357
# y=1 p=0.6 perte=0.511
# y=0 p=0.1 perte=0.105
# moyenne = 0.299

import math

def bce(y, p):
    return -(y * math.log(p) + (1 - y) * math.log(1 - p))

etiquettes = [1, 0, 1, 0]
probas = [0.8, 0.3, 0.6, 0.1]
pertes = [bce(y, p) for y, p in zip(etiquettes, probas)]
for y, p, l in zip(etiquettes, probas, pertes):
    print(f"y={y} p={p} perte={l:.3f}")
print(f"moyenne = {sum(pertes) / len(pertes):.3f}")
