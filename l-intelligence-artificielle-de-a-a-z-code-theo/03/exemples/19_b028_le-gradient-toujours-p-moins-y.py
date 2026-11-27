# Exemple 19 — Le gradient : toujours p moins y
# Sortie attendue :
# ['0.659', '0.242', '-0.901']

import math

def softmax(scores):
    m = max(scores)
    exps = [math.exp(s - m) for s in scores]
    return [e / sum(exps) for e in exps]

p = softmax([2.0, 1.0, 0.1])
y = [0, 0, 1]
gradient = [pk - yk for pk, yk in zip(p, y)]
print([f"{g:.3f}" for g in gradient])
