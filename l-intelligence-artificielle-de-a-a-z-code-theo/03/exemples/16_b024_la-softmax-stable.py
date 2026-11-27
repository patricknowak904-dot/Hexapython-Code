# Exemple 16 — La softmax stable
# Sortie attendue :
# ['0.665', '0.245', '0.090']
# ['0.665', '0.245', '0.090']

import math

def softmax(scores):
    m = max(scores)
    exps = [math.exp(s - m) for s in scores]
    total = sum(exps)
    return [e / total for e in exps]

for scores in ([2, 1, 0], [1000, 999, 998]):
    probas = softmax(scores)
    print([f"{p:.3f}" for p in probas])
