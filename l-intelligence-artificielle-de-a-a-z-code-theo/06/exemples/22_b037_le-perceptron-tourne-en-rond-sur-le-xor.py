# Exemple 22 — Le perceptron tourne en rond sur le XOR
# Sortie attendue :
# époque 1 : (-1, 0, 0)
# époque 2 : (-1, 0, 1)
# époque 3 : (-1, 0, 1)
# déjà vu à l'époque 2

def marche(z):
    return 1 if z > 0 else 0

donnees = [((0, 0), 0), ((0, 1), 1),
           ((1, 0), 1), ((1, 1), 0)]
w1, w2, b = 0, 0, 0
vus = {}
for epoque in range(1, 101):
    for (x1, x2), y in donnees:
        erreur = y - marche(w1 * x1 + w2 * x2 + b)
        w1 += erreur * x1
        w2 += erreur * x2
        b += erreur
    etat = (w1, w2, b)
    print("époque", epoque, ":", etat)
    if etat in vus:
        print("déjà vu à l'époque", vus[etat])
        break
    vus[etat] = epoque
