# Exemple 28 — L'entraînement complet (extrait)

import math
# Extrait : X_train (3680 e-mails x 57 mesures), y_train
X_train = [[math.log(v + 0.1) for v in x] for x in X_train]
w = [0.0] * 57
b = 0.0
taux = 0.1

for epoque in range(200):
    for lot in mini_lots(X_train, y_train, taille=32):
        gw = [0.0] * 57
        gb = 0.0
        for x, y in lot:
            z = b + sum(wj * xj for wj, xj in zip(w, x))
            p = sigmoide(z)
            for j in range(57):
                gw[j] += (p - y) * x[j]
            gb += p - y
        for j in range(57):
            w[j] -= taux * gw[j] / len(lot)
        b -= taux * gb / len(lot)
