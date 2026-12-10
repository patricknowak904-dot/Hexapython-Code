# Exemple 15 — Standardisation (score z) des âges
# Sortie attendue :
# 27.25 14.72
# [-0.36, 0.73, -0.08, 0.53, 1.82, -1.72, -0.02, -0.9]

import statistics

ages = [22, 38, 26, 35, 54, 2, 27, 14]
moy = statistics.mean(ages)
ecart = statistics.pstdev(ages)
print(moy, round(ecart, 2))
z = [round((a - moy) / ecart, 2) for a in ages]
print(z)
