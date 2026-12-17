# Exemple 18 — Le perceptron face au XOR
# Sortie attendue :
# époque 1 erreurs : 2
# époque 2 erreurs : 3
# époque 3 erreurs : 4
# époque 4 erreurs : 4
# époque 5 erreurs : 4
# époque 6 erreurs : 4
# poids [-1, 0] biais 1
# [1, 1, 0, 0]

donnees = [((0, 0), 0), ((0, 1), 1),
           ((1, 0), 1), ((1, 1), 0)]
w = [0, 0]
b = 0

def predire(x):
    s = w[0] * x[0] + w[1] * x[1] + b
    return 1 if s > 0 else 0

for epoque in range(1, 7):
    erreurs = 0
    for x, y in donnees:
        e = y - predire(x)
        if e != 0:
            erreurs += 1
            w[0] += e * x[0]
            w[1] += e * x[1]
            b += e
    print("époque", epoque, "erreurs :", erreurs)

print("poids", w, "biais", b)
print([predire(x) for x, _ in donnees])
