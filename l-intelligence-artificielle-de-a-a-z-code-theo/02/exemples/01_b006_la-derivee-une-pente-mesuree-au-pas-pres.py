# Exemple 1 — La dérivée : une pente mesurée au pas près
# Sortie attendue :
# 0 -6.0
# 3 0.0
# 5 4.0

def altitude(x):
    return (x - 3) ** 2

def pente(x, h=0.0001):
    return (altitude(x + h) - altitude(x)) / h

for x in [0, 3, 5]:
    print(x, round(pente(x), 2))
