# Exemple 5 — La fonction seuil de Rosenblatt
# Sortie attendue :
# -2.5 -> 0
# -0.1 -> 0
# 0 -> 1
# 0.1 -> 1
# 3 -> 1

def seuil(z):
    return 1 if z >= 0 else 0

for z in [-2.5, -0.1, 0, 0.1, 3]:
    print(z, "->", seuil(z))
