# Exemple 2 — Le perceptron complet apprend la porte ET
# Sortie attendue :
# poids: [2, 1] biais: -2
# [0, 0, 0, 1]

def predire(w, b, x):
    s = w[0] * x[0] + w[1] * x[1] + b
    return 1 if s > 0 else 0

donnees = [((0, 0), 0), ((0, 1), 0),
           ((1, 0), 0), ((1, 1), 1)]

w, b, lr = [0, 0], 0, 1

for epoque in range(10):
    for x, y in donnees:
        erreur = y - predire(w, b, x)
        w[0] += lr * erreur * x[0]
        w[1] += lr * erreur * x[1]
        b += lr * erreur

print("poids:", w, "biais:", b)
print([predire(w, b, x) for x, _ in donnees])
