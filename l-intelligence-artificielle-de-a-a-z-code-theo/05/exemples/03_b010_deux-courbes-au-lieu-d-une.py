# Exemple 3 — Deux courbes au lieu d'une
# Sortie attendue :
# ép 1 | train 0.90 | valid 0.95 | écart 0.05
# ép 2 | train 0.55 | valid 0.62 | écart 0.07
# ép 3 | train 0.35 | valid 0.45 | écart 0.10
# ép 4 | train 0.22 | valid 0.40 | écart 0.18
# ép 5 | train 0.14 | valid 0.42 | écart 0.28
# ép 6 | train 0.09 | valid 0.48 | écart 0.39
# ép 7 | train 0.05 | valid 0.57 | écart 0.52
# ép 8 | train 0.03 | valid 0.66 | écart 0.63

train = [0.90, 0.55, 0.35, 0.22, 0.14, 0.09, 0.05, 0.03]
valid = [0.95, 0.62, 0.45, 0.40, 0.42, 0.48, 0.57, 0.66]
for i, (t, v) in enumerate(zip(train, valid), start=1):
    ecart = v - t
    print(f"ép {i} | train {t:.2f} | valid {v:.2f}"
          f" | écart {ecart:.2f}")
