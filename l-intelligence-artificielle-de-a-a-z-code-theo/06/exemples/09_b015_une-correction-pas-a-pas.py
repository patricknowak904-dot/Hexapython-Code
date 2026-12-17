# Exemple 9 — Une correction, pas à pas
# Sortie attendue :
# avant : 1 erreur : -1
# poids : [0, -1] biais : -1
# après : 0

w = [0, 0]
b = 0
x = [0, 1]
cible = 0

def predire(w, b, x):
    z = w[0] * x[0] + w[1] * x[1] + b
    return 1 if z >= 0 else 0

pred = predire(w, b, x)
erreur = cible - pred
print("avant :", pred, "erreur :", erreur)
w = [w[0] + erreur * x[0], w[1] + erreur * x[1]]
b = b + erreur
print("poids :", w, "biais :", b)
print("après :", predire(w, b, x))
