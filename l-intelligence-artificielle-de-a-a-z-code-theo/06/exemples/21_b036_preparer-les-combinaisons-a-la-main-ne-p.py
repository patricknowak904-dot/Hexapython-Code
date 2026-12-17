# Exemple 21 — Préparer les combinaisons à la main ne passe pas à l'échelle
# Sortie attendue :
# 2 entrées : 1 paires, 0 triplets
# 10 entrées : 45 paires, 120 triplets
# 100 entrées : 4950 paires, 161700 triplets
# 784 entrées : 306936 paires, 80007984 triplets

def paires(n):
    return n * (n - 1) // 2

def triplets(n):
    return n * (n - 1) * (n - 2) // 6

for n in [2, 10, 100, 784]:
    print(n, "entrées :", paires(n), "paires,",
          triplets(n), "triplets")
