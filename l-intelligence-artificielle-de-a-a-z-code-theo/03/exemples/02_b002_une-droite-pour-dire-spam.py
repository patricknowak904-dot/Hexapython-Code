# Exemple 2 — Une droite pour dire « spam » ?
# Sortie attendue :
# 0 -> -0.2
# 3 -> 0.1
# 8 -> 0.6
# 15 -> 1.3

def score(n_exclamations):
    return 0.1 * n_exclamations - 0.2

for n in [0, 3, 8, 15]:
    print(n, "->", round(score(n), 2))
