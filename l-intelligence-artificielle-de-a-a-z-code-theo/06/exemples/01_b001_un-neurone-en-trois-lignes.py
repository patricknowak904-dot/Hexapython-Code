# Exemple 1 — Un neurone en trois lignes
# Sortie attendue :
# 0 0 -> 0
# 0 1 -> 0
# 1 0 -> 0
# 1 1 -> 1

def neurone(x1, x2):
    s = 1.0 * x1 + 1.0 * x2 - 1.5
    return 1 if s > 0 else 0

for a in (0, 1):
    for b in (0, 1):
        print(a, b, "->", neurone(a, b))
