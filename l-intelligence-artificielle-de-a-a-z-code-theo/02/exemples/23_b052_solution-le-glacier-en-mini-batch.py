# Exemple 23 — Solution : le glacier en mini-batch
# Sortie attendue :
# taux 0.0001 : trop lent
# taux 0.02 : ok, w=3.000 b=2.000
# taux 0.1 : diverge

X = [1, 2, 3, 4, 5, 6]        # heures de soleil
Y = [5, 8, 11, 14, 17, 20]    # cornets vendus (dizaines)

def cout(w, b):
    s = 0.0
    for x, y in zip(X, Y):
        e = w * x + b - y
        s += e * e
    return s / len(X)

def entraine(taux, epoques=3000, taille=2):
    w, b = 0.0, 0.0
    for _ in range(epoques):
        for i in range(0, len(X), taille):
            xs, ys = X[i:i + taille], Y[i:i + taille]
            gw = gb = 0.0
            for x, y in zip(xs, ys):
                e = w * x + b - y
                gw += 2 * e * x / len(xs)
                gb += 2 * e / len(xs)
            w, b = w - taux * gw, b - taux * gb
        if abs(w) > 1e6:
            return "diverge", w, b
    if cout(w, b) > 0.01:
        return "trop lent", w, b
    return "ok", w, b

for taux in [0.0001, 0.02, 0.1]:
    verdict, w, b = entraine(taux)
    if verdict == "ok":
        print(f"taux {taux} : ok, w={w:.3f} b={b:.3f}")
    else:
        print(f"taux {taux} : {verdict}")
