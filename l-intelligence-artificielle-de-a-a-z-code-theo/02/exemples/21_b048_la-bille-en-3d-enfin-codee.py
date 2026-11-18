# Exemple 21 — La bille en 3D, enfin codée
# Sortie attendue :
# pas  0 : x=-2.000 y=3.000 alt=29.000
# pas  5 : x=0.689 y=1.020 alt=2.719
# pas 10 : x=1.571 y=1.000 alt=1.184
# pas 15 : x=1.859 y=1.000 alt=1.020
# pas 20 : x=1.954 y=1.000 alt=1.002

def altitude(x, y):
    return (x - 2) ** 2 + 3 * (y - 1) ** 2 + 1

def pente(x, y):
    return 2 * (x - 2), 6 * (y - 1)

x, y = -2.0, 3.0
taux = 0.1
for pas in range(21):
    if pas % 5 == 0:
        print(f"pas {pas:2d} : x={x:.3f} y={y:.3f} "
              f"alt={altitude(x, y):.3f}")
    gx, gy = pente(x, y)
    x = x - taux * gx
    y = y - taux * gy
