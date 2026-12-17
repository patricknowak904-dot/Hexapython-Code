# Exemple 19 — Et avec une sigmoïde ? Une chance sur deux
# Sortie attendue :
# (0, 0) attendu 0 proba 0.5
# (0, 1) attendu 1 proba 0.5
# (1, 0) attendu 1 proba 0.5
# (1, 1) attendu 0 proba 0.5

import math

donnees = [((0, 0), 0), ((0, 1), 1),
           ((1, 0), 1), ((1, 1), 0)]
w1 = w2 = b = 0.0

def proba(x1, x2):
    s = w1 * x1 + w2 * x2 + b
    return 1 / (1 + math.exp(-s))

for pas in range(1000):
    g1 = g2 = gb = 0.0
    for (x1, x2), y in donnees:
        ecart = proba(x1, x2) - y
        g1 += ecart * x1
        g2 += ecart * x2
        gb += ecart
    w1 -= 0.5 * g1
    w2 -= 0.5 * g2
    b -= 0.5 * gb

for (x1, x2), y in donnees:
    p = proba(x1, x2)
    print((x1, x2), "attendu", y, "proba", round(p, 2))
