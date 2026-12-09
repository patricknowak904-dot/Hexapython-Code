# Exemple 8 — Lambda en action : le poids qui rétrécit
# Sortie attendue :
# lambda=0 -> poids=2.0
# lambda=10 -> poids=1.5
# lambda=30 -> poids=1.0
# lambda=90 -> poids=0.5

xs = [1, 2, 3, 4]
ys = [2, 4, 6, 8]
sxy = sum(x * y for x, y in zip(xs, ys))
sxx = sum(x * x for x in xs)

def poids_ridge(lam):
    return sxy / (sxx + lam)

for lam in [0, 10, 30, 90]:
    print(f"lambda={lam} -> poids={poids_ridge(lam)}")
