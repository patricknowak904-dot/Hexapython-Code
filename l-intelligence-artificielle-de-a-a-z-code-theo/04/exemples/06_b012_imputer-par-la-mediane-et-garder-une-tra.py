# Exemple 6 — Imputer par la médiane, et garder une trace
# Sortie attendue :
# Moyenne : 30.3
# Médiane : 35
# [22, 38, 26, 35, 35, 35, 54, 2]
# [0, 0, 0, 0, 0, 1, 0, 0]

from statistics import mean, median
ages = [22, 38, 26, 35, 35, None, 54, 2]
connus = [a for a in ages if a is not None]
print("Moyenne :", round(mean(connus), 1))
print("Médiane :", median(connus))
med = median(connus)
remplis = [med if a is None else a for a in ages]
manquant = [int(a is None) for a in ages]
print(remplis)
print(manquant)
