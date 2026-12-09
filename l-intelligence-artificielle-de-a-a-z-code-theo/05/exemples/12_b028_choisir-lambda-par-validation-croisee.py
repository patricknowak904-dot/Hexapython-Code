# Exemple 12 — Choisir lambda par validation croisée
# Sortie attendue :
# lambda=0     erreur=2.37
# lambda=10    erreur=2.23
# lambda=100   erreur=2.16
# lambda=1000  erreur=2.43
# meilleur lambda : 100

xs = [1, 2, 3, 4, 5, 6]
ys = [1, 0, -1, 3, 0, 2]
k = 3

def entrainer(idx, lam):
    sxy = sum(xs[i] * ys[i] for i in idx)
    sxx = sum(xs[i] ** 2 for i in idx)
    return sxy / (sxx + lam)

def erreur_cv(lam):
    total = 0
    for f in range(k):
        val = [i for i in range(len(xs)) if i % k == f]
        train = [i for i in range(len(xs)) if i % k != f]
        w = entrainer(train, lam)
        err = [(w * xs[i] - ys[i]) ** 2 for i in val]
        total += sum(err) / len(err)
    return total / k

scores = {}
for lam in [0, 10, 100, 1000]:
    scores[lam] = erreur_cv(lam)
    print(f"lambda={lam:<5} erreur={scores[lam]:.2f}")
print("meilleur lambda :", min(scores, key=scores.get))
