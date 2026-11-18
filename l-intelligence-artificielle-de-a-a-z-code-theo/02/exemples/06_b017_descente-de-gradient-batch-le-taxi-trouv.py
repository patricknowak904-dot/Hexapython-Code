# Exemple 6 — Descente de gradient batch : le taxi trouve son tarif
# Sortie attendue :
# 0 0.00 0.00 41.00
# 1 1.75 0.60 1.13
# 2 2.04 0.70 0.04
# 1000 2.00 1.00 0.00

km = [1, 2, 3, 4]
prix = [3, 5, 7, 9]
n = len(km)

def mse(w, b):
    return sum((w*x + b - y)**2
               for x, y in zip(km, prix)) / n

def gradient(w, b):
    dw = db = 0
    for x, y in zip(km, prix):
        erreur = w*x + b - y
        dw += 2 * erreur * x / n
        db += 2 * erreur / n
    return dw, db

w, b = 0, 0
pas = 0.05
print(0, f"{w:.2f}", f"{b:.2f}", f"{mse(w, b):.2f}")
for i in range(1, 1001):
    dw, db = gradient(w, b)
    w = w - pas * dw
    b = b - pas * db
    if i in (1, 2, 1000):
        c = mse(w, b)
        print(i, f"{w:.2f}", f"{b:.2f}", f"{c:.2f}")
