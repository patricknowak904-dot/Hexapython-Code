# Exemple 14 — La softmax en quatre lignes
# Sortie attendue :
# perso  0.659
# promo  0.242
# spam   0.099
# total  1.000

import math

def softmax(scores):
    exps = [math.exp(s) for s in scores]
    total = sum(exps)
    return [e / total for e in exps]

dossiers = ["perso", "promo", "spam"]
scores = [2.0, 1.0, 0.1]
probas = softmax(scores)
for d, p in zip(dossiers, probas):
    print(f"{d:6s} {p:.3f}")
print(f"total  {sum(probas):.3f}")
