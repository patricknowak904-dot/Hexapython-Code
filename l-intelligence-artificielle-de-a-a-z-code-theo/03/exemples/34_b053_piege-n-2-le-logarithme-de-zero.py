# Exemple 34 — Piège n°2 : le logarithme de zéro
# Sortie attendue :
# plantage : log(0) n'existe pas
# 16.12
# 0.11

import math

def entropie_croisee(y, p):
    return -(y * math.log(p) + (1 - y) * math.log(1 - p))

def entropie_sure(y, p, eps=1e-7):
    p = min(max(p, eps), 1 - eps)
    return entropie_croisee(y, p)

try:
    print(entropie_croisee(1, 0.0))
except ValueError:
    print("plantage : log(0) n'existe pas")

print(round(entropie_sure(1, 0.0), 2))
print(round(entropie_sure(1, 0.9), 2))
