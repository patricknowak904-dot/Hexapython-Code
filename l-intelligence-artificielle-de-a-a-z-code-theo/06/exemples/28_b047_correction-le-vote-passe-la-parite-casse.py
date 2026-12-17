# Exemple 28 — Correction : le vote passe, la parité casse
# Sortie attendue :
# Majorité : appris en 4 époques, w=[1, 1, 1] b=-1
# Parité   : échec après 20 époques

from itertools import product

def entrainer(table, epoques=20):
    w = [0, 0, 0]
    b = 0
    for n in range(1, epoques + 1):
        erreurs = 0
        for x, cible in table:
            s = sum(wi * xi for wi, xi in zip(w, x)) + b
            e = cible - (1 if s > 0 else 0)
            if e:
                erreurs += 1
                w = [wi + e * xi for wi, xi in zip(w, x)]
                b += e
        if erreurs == 0:
            return f"appris en {n} époques, w={w} b={b}"
    return f"échec après {epoques} époques"

entrees = list(product([0, 1], repeat=3))
majorite = [(x, int(sum(x) >= 2)) for x in entrees]
parite = [(x, sum(x) % 2) for x in entrees]
print("Majorité :", entrainer(majorite))
print("Parité   :", entrainer(parite))
