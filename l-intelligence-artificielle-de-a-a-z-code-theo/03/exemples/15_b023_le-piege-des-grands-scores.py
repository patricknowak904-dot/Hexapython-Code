# Exemple 15 — Le piège des grands scores
# Erreur attendue : OverflowError: math range error

import math

def softmax(scores):
    exps = [math.exp(s) for s in scores]
    total = sum(exps)
    return [e / total for e in exps]

print(softmax([1000, 999, 998]))
