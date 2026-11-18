# Exemple 19 — Le piège des échelles
# Sortie attendue :
# en mètres : -102000
# en km     : -102
# étages    : -96

duree = [11, 23, 32]        # minutes de livraison
etages = [1, 3, 2]
metres = [1000, 2000, 3000]
km = [m / 1000 for m in metres]

def gradient(xs, ys):
    # au départ, tous les poids valent zéro
    s = sum(-y * x for x, y in zip(xs, ys))
    return round(2 / len(ys) * s)

print("en mètres :", gradient(metres, duree))
print("en km     :", gradient(km, duree))
print("étages    :", gradient(etages, duree))
