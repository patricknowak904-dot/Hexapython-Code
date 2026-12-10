# Exemple 7 — Détecter les valeurs aberrantes avec les quartiles
# Sortie attendue :
# Q1 : 8.0 | Q3 : 53.0
# Seuil haut : 120.5
# Aberrants : [512]

from statistics import quantiles
prix = [7, 71, 8, 53, 8, 8, 52, 21, 11, 30, 512]
q1, q2, q3 = quantiles(prix, n=4)
ecart = q3 - q1
haut = q3 + 1.5 * ecart
print("Q1 :", q1, "| Q3 :", q3)
print("Seuil haut :", haut)
aberrants = [p for p in prix if p > haut]
print("Aberrants :", aberrants)
