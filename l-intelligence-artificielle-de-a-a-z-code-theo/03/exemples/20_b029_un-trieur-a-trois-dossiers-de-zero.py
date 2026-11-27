# Exemple 20 — Un trieur à trois dossiers, de zéro
# Sortie attendue :
# bien classés : 6 / 6
# (0.8, 0.1) -> promo
# (0.05, 0.05) -> perso
# (0.2, 0.8) -> spam

import math

def softmax(s):
    m = max(s)
    e = [math.exp(v - m) for v in s]
    t = sum(e)
    return [v / t for v in e]
classes = ["perso", "promo", "spam"]
X = [(0.0, 0.0), (0.2, 0.1), (1.0, 0.0),
     (0.9, 0.2), (0.0, 1.0), (0.1, 0.9)]
Y = [0, 0, 1, 1, 2, 2]
W = [[0.0, 0.0] for _ in classes]
b = [0.0, 0.0, 0.0]
def scores(x):
    return [W[k][0] * x[0] + W[k][1] * x[1] + b[k]
            for k in range(3)]
for epoque in range(1000):
    gW = [[0.0, 0.0] for _ in classes]
    gb = [0.0, 0.0, 0.0]
    for x, y in zip(X, Y):
        p = softmax(scores(x))
        for k in range(3):
            err = p[k] - (1 if k == y else 0)
            gW[k][0] += err * x[0] / len(X)
            gW[k][1] += err * x[1] / len(X)
            gb[k] += err / len(X)
    for k in range(3):
        W[k][0] -= 0.5 * gW[k][0]
        W[k][1] -= 0.5 * gW[k][1]
        b[k] -= 0.5 * gb[k]
def predire(x):
    p = softmax(scores(x))
    return classes[p.index(max(p))]
ok = sum(predire(x) == classes[y] for x, y in zip(X, Y))
print("bien classés :", ok, "/", len(X))
for x in [(0.8, 0.1), (0.05, 0.05), (0.2, 0.8)]:
    print(x, "->", predire(x))
