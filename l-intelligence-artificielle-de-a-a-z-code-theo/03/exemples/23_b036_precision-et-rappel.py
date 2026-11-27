# Exemple 23 — Précision et rappel
# Sortie attendue :
# Précision : 0.80
# Rappel    : 0.60

vp, fp, fn = 12, 3, 8
precision = vp / (vp + fp)
rappel = vp / (vp + fn)
print(f"Précision : {precision:.2f}")
print(f"Rappel    : {rappel:.2f}")
