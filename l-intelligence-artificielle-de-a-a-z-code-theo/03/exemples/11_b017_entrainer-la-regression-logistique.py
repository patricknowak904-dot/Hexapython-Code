# Exemple 11 — Entraîner la régression logistique
# Sortie attendue :
# perte au départ : 0.693
# la perte a baissé : True
# bonnes réponses : 6/6
# (5, 1) spam
# (0, 1) normal

import math

def sigmoide(z):
    return 1 / (1 + math.exp(-z))

# (points d'exclamation, mot "gratuit") -> spam ?
X = [(0, 0), (1, 0), (1, 1), (3, 1), (4, 0), (4, 1)]
Y = [0, 0, 0, 1, 1, 1]
w1, w2, b, pas = 0.0, 0.0, 0.0, 0.1

def proba(x1, x2):
    return sigmoide(w1 * x1 + w2 * x2 + b)

def perte():
    total = 0.0
    for (x1, x2), y in zip(X, Y):
        p = proba(x1, x2)
        total -= y * math.log(p) + (1 - y) * math.log(1 - p)
    return total / len(X)

depart = perte()
for epoque in range(5000):
    g1 = g2 = gb = 0.0
    for (x1, x2), y in zip(X, Y):
        e = proba(x1, x2) - y
        g1, g2, gb = g1 + e * x1, g2 + e * x2, gb + e
    w1 -= pas * g1 / 6
    w2 -= pas * g2 / 6
    b -= pas * gb / 6

print(f"perte au départ : {depart:.3f}")
print(f"la perte a baissé : {perte() < depart}")
justes = sum((proba(*x) >= 0.5) == (y == 1)
             for x, y in zip(X, Y))
print(f"bonnes réponses : {justes}/6")
for mail in [(5, 1), (0, 1)]:
    print(mail, "spam" if proba(*mail) >= 0.5 else "normal")
