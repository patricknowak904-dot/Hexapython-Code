# Exemple 8 — Trois tailles de pas, dix pas chacun
# Sortie attendue :
# 0.01 0.549 6.008
# 0.4 3.0 0.0
# 1.1 -15.575 345.038

def cout(w):
    return (w - 3) ** 2

def gradient(w):
    return 2 * (w - 3)

for pas in [0.01, 0.4, 1.1]:
    w = 0.0
    for _ in range(10):
        w = w - pas * gradient(w)
    print(pas, round(w, 3), round(cout(w), 3))
