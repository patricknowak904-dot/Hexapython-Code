# Exemple 9 — La divergence, pas à pas
# Sortie attendue :
# 1 6.6 12.96
# 2 -1.32 18.66
# 3 8.18 26.87
# 4 -3.22 38.7
# 5 10.46 55.73
# 6 -5.96 80.24

def cout(w):
    return (w - 3) ** 2

w = 0.0
pas = 1.1
for i in range(1, 7):
    w = w - pas * 2 * (w - 3)
    print(i, round(w, 2), round(cout(w), 2))
