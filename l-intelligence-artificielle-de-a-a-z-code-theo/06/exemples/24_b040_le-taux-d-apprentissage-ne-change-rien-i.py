# Exemple 24 — Le taux d'apprentissage ne change rien… ici
# Sortie attendue :
# taux 1 -> (2, 1, -2)
# taux 0.25 -> (0.5, 0.25, -0.5)
# taux 10 -> (20, 10, -20)

def marche(z):
    return 1 if z > 0 else 0

et = [((0, 0), 0), ((0, 1), 0),
      ((1, 0), 0), ((1, 1), 1)]

def entrainer(taux):
    w1, w2, b = 0, 0, 0
    for _ in range(20):
        for (x1, x2), y in et:
            e = y - marche(w1 * x1 + w2 * x2 + b)
            w1 += taux * e * x1
            w2 += taux * e * x2
            b += taux * e
    return w1, w2, b

for taux in [1, 0.25, 10]:
    print("taux", taux, "->", entrainer(taux))
