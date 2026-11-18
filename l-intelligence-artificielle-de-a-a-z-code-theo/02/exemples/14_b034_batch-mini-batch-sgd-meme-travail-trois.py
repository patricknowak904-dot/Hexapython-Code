# Exemple 14 — Batch, mini-batch, SGD : même travail, trois résultats
# Sortie attendue :
# batch      : w = 1.606 en 10 pas
# mini-batch : w = 1.933 en 20 pas
# SGD        : w = 1.998 en 40 pas

xs = [1, 2, 3, 4]
ys = [2, 4, 6, 8]  # le bon poids vaut 2

def entraine(taille, epoques=10, lr=0.01):
    w, pas = 0.0, 0
    for _ in range(epoques):
        for i in range(0, len(xs), taille):
            lx = xs[i:i + taille]
            ly = ys[i:i + taille]
            g = sum(2 * (w * x - y) * x
                    for x, y in zip(lx, ly)) / len(lx)
            w -= lr * g
            pas += 1
    return w, pas

reglages = [("batch", 4), ("mini-batch", 2), ("SGD", 1)]
for nom, t in reglages:
    w, pas = entraine(t)
    print(f"{nom:<10} : w = {w:.3f} en {pas} pas")
