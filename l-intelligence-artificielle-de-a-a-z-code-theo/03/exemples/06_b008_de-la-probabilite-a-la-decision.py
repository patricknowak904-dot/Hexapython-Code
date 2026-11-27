# Exemple 6 — De la probabilité à la décision
# Sortie attendue :
# 0.05 -> normal
# 0.40 -> normal
# 0.60 -> spam
# 0.95 -> spam

import math

def sigmoide(z):
    return 1 / (1 + math.exp(-z))

def decide(z, seuil=0.5):
    p = sigmoide(z)
    etiquette = "spam" if p >= seuil else "normal"
    return f"{p:.2f} -> {etiquette}"

for z in [-3.0, -0.4, 0.4, 3.0]:
    print(decide(z))
