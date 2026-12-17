# Exemple 20 — La triche : une troisième entrée x1 × x2
# Sortie attendue :
# erreurs par époque : [2, 3, 4, 3, 1, 2, 1, 0]
# poids [1, 1, -3] biais 0
# [0, 1, 1, 0]

donnees = [((0, 0), 0), ((0, 1), 1),
           ((1, 0), 1), ((1, 1), 0)]
w = [0, 0, 0]
b = 0

def entrees(x):
    return [x[0], x[1], x[0] * x[1]]

def predire(x):
    e = entrees(x)
    s = sum(wi * ei for wi, ei in zip(w, e)) + b
    return 1 if s > 0 else 0

historique = []
for epoque in range(20):
    erreurs = 0
    for x, y in donnees:
        d = y - predire(x)
        if d != 0:
            erreurs += 1
            e = entrees(x)
            for i in range(3):
                w[i] += d * e[i]
            b += d
    historique.append(erreurs)
    if erreurs == 0:
        break

print("erreurs par époque :", historique)
print("poids", w, "biais", b)
print([predire(x) for x, _ in donnees])
