# Exemple 16 — Le piège des unités
# Sortie attendue :
# en litres      : 4.00 cm
# en millilitres : 8.00 cm

def ridge(xs, ys, lam):
    sxy = sum(x * y for x, y in zip(xs, ys))
    sxx = sum(x * x for x in xs)
    return sxy / (sxx + lam)

pousse = [2, 4, 6]  # cm gagnés
litres = [1, 2, 3]
millilitres = [1000, 2000, 3000]
lam = 14

w_l = ridge(litres, pousse, lam)
w_ml = ridge(millilitres, pousse, lam)
print(f"en litres      : {w_l * 4:.2f} cm")
print(f"en millilitres : {w_ml * 4000:.2f} cm")
