# Exemple 11 — Le même neurone apprend la porte OU
# Sortie attendue :
# époques : 4
# poids : [1, 1] biais : 0
# (0, 0) -> 0
# (0, 1) -> 1
# (1, 0) -> 1
# (1, 1) -> 1

def predire(x, w, b):
    s = w[0] * x[0] + w[1] * x[1] + b
    return 1 if s > 0 else 0

donnees = [((0, 0), 0), ((0, 1), 1),
           ((1, 0), 1), ((1, 1), 1)]
w, b, lr = [0, 0], 0, 1
for epoque in range(10):
    erreurs = 0
    for x, y in donnees:
        e = y - predire(x, w, b)
        if e != 0:
            erreurs += 1
            w[0] += lr * e * x[0]
            w[1] += lr * e * x[1]
            b += lr * e
    if erreurs == 0:
        break
print("époques :", epoque + 1)
print("poids :", w, "biais :", b)
for x, y in donnees:
    print(x, "->", predire(x, w, b))
