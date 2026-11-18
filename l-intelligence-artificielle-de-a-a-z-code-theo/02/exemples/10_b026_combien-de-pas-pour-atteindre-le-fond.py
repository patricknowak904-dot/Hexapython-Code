# Exemple 10 — Combien de pas pour atteindre le fond ?
# Sortie attendue :
# 0.001 trop lent
# 0.01 169
# 0.1 16
# 0.4 3
# 0.9 16
# 1.1 diverge

def nb_pas(pas):
    w = 0.0
    for i in range(1, 1001):
        w = w - pas * 2 * (w - 3)
        if (w - 3) ** 2 < 0.01:
            return i
        if (w - 3) ** 2 > 1e6:
            return "diverge"
    return "trop lent"

for pas in [0.001, 0.01, 0.1, 0.4, 0.9, 1.1]:
    print(pas, nb_pas(pas))
