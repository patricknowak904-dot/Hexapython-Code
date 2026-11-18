# Exemple 2 — Trente pas à contre-pente
# Sortie attendue :
# 1 0.6
# 2 1.08
# 3 1.464
# 10 2.6779
# 30 2.9963

def pente(x):
    return 2 * (x - 3)

x = 0.0
pas = 0.1
for etape in range(1, 31):
    x = x - pas * pente(x)
    if etape in (1, 2, 3, 10, 30):
        print(etape, round(x, 4))
