# Exemple 5 — Le gradient de la MSE sur quatre courses de taxi
# Sortie attendue :
# 41.0
# (-35.0, -12.0)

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

print(mse(0, 0))
print(gradient(0, 0))
