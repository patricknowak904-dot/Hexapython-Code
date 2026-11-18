# Exemple 4 — Trois pas sur le bol
# Sortie attendue :
# 1 3.200 0.800 12.160
# 2 2.560 0.320 6.861
# 3 2.048 0.128 4.243

def cout(a, b):
    return a**2 + 3 * b**2

a, b = 4, 2
pas = 0.1
for i in range(1, 4):
    da, db = 2 * a, 6 * b
    a = a - pas * da
    b = b - pas * db
    print(i, f"{a:.3f}", f"{b:.3f}", f"{cout(a, b):.3f}")
