# Exemple 17 — La sigmoïde, une softmax déguisée
# Sortie attendue :
# sigmoïde       : 0.8176
# softmax [z, 0] : 0.8176

import math

def sigmoide(z):
    return 1 / (1 + math.exp(-z))

def softmax(scores):
    m = max(scores)
    exps = [math.exp(s - m) for s in scores]
    return [e / sum(exps) for e in exps]

print(f"sigmoïde       : {sigmoide(1.5):.4f}")
print(f"softmax [z, 0] : {softmax([1.5, 0])[0]:.4f}")
