# Exemple 32 — Piège n°1 : la sigmoïde qui déborde
# Erreur attendue : OverflowError: math range error

import math

def sigmoide(z):
    return 1 / (1 + math.exp(-z))

score = -1000  # un e-mail ultra-propre
print(sigmoide(score))
