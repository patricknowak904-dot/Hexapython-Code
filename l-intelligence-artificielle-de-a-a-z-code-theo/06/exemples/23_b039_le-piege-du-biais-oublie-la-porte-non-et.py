# Exemple 23 — Le piège du biais oublié : la porte NON-ET
# Sortie attendue :
# sans biais : [0, 0, 0, 0]
# avec biais : [1, 1, 1, 0]

def marche(z):
    return 1 if z > 0 else 0

nand = [((0, 0), 1), ((0, 1), 1),
        ((1, 0), 1), ((1, 1), 0)]

def entrainer(avec_biais):
    w1, w2, b = 0, 0, 0
    for _ in range(20):
        for (x1, x2), y in nand:
            e = y - marche(w1 * x1 + w2 * x2 + b)
            w1 += e * x1
            w2 += e * x2
            if avec_biais:
                b += e
    return [marche(w1 * x1 + w2 * x2 + b)
            for (x1, x2), _ in nand]

print("sans biais :", entrainer(False))
print("avec biais :", entrainer(True))
