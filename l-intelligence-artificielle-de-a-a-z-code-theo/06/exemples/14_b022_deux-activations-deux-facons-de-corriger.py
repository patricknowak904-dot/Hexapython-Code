# Exemple 14 — Deux activations, deux façons de corriger
# Sortie attendue :
# -0.3 | perceptron : 1 | logistique : 0.574
# 0.3 | perceptron : 0 | logistique : 0.426
# 3.0 | perceptron : 0 | logistique : 0.047

import math

def seuil(s):
    return 1 if s > 0 else 0

def sigmoide(s):
    return 1 / (1 + math.exp(-s))

y = 1  # la bonne réponse
for s in (-0.3, 0.3, 3.0):
    e_perc = y - seuil(s)
    e_logi = y - sigmoide(s)
    print(s, "| perceptron :", e_perc,
          "| logistique :", round(e_logi, 3))
