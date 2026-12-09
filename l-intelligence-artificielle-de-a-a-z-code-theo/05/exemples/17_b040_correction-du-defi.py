# Exemple 17 — Correction du défi
# Sortie attendue :
# époque gardée : 3
# écart à la fin : 0.47
# écart gardé    : 0.15

train = [0.80, 0.40, 0.20, 0.10, 0.05]
val = [0.85, 0.50, 0.35, 0.40, 0.52]

meilleure = val.index(min(val))
ecart_fin = val[-1] - train[-1]
ecart_best = val[meilleure] - train[meilleure]

print("époque gardée :", meilleure + 1)
print(f"écart à la fin : {ecart_fin:.2f}")
print(f"écart gardé    : {ecart_best:.2f}")
