# Exemple 13 — Normalisation min-max des âges
# Sortie attendue :
# [0.38, 0.69, 0.46, 0.63, 1.0, 0.0, 0.48, 0.23]

ages = [22, 38, 26, 35, 54, 2, 27, 14]
mini, maxi = min(ages), max(ages)
norm = [(a - mini) / (maxi - mini) for a in ages]
print([round(x, 2) for x in norm])
