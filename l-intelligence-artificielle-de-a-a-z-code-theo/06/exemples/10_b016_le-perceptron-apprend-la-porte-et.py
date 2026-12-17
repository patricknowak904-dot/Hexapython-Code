# Exemple 10 — Le perceptron apprend la porte ET
# Sortie attendue :
# époque 1 fautes : 2 w = [1, 1] b = 0
# époque 2 fautes : 3 w = [2, 1] b = -1
# époque 3 fautes : 3 w = [2, 1] b = -2
# époque 4 fautes : 2 w = [2, 2] b = -2
# époque 5 fautes : 1 w = [2, 1] b = -3
# époque 6 fautes : 0 w = [2, 1] b = -3

donnees = [((0, 0), 0), ((0, 1), 0),
           ((1, 0), 0), ((1, 1), 1)]
w = [0, 0]
b = 0

def predire(x):
    z = w[0] * x[0] + w[1] * x[1] + b
    return 1 if z >= 0 else 0

for epoque in range(1, 11):
    fautes = 0
    for x, cible in donnees:
        erreur = cible - predire(x)
        if erreur != 0:
            fautes += 1
            w[0] += erreur * x[0]
            w[1] += erreur * x[1]
            b += erreur
    print("époque", epoque, "fautes :", fautes,
          "w =", w, "b =", b)
    if fautes == 0:
        break
