# Exemple 7 — La pénalité L2 : faire payer les gros poids
# Sortie attendue :
# sage 0.025 0.15
# fou 0.0 24.2

def mse(erreurs):
    return sum(e * e for e in erreurs) / len(erreurs)

def penalite_l2(poids, lam):
    return lam * sum(w * w for w in poids)

sage = [1.0, 0.5]
fou = [1.0, 12.0, -9.0, 4.0]
err_sage = [0.2, -0.1, 0.1, -0.2]
err_fou = [0.0, 0.0, 0.0, 0.0]

lam = 0.1
for nom, w, e in [("sage", sage, err_sage),
                  ("fou", fou, err_fou)]:
    total = mse(e) + penalite_l2(w, lam)
    print(nom, round(mse(e), 3), round(total, 3))
