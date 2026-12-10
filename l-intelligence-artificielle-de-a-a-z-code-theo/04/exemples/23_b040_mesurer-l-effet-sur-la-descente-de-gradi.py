# Exemple 23 — Mesurer l'effet sur la descente de gradient
# Sortie attendue :
# Brut : -15.0 -0.25 rapport 60.0
# Standard : -0.5 -0.5 rapport 1.0

tarif = [70, 10, 70, 10]
femme = [1, 0, 1, 0]
survie = [1, 0, 1, 0]

def pente(col):
    # poids à zéro : p = 0.5 pour tout le monde
    total = sum((0.5 - y) * x for x, y in zip(col, survie))
    return total / len(col)

def standard(col):
    m = sum(col) / len(col)
    v = sum((x - m) ** 2 for x in col) / len(col)
    return [(x - m) / v ** 0.5 for x in col]

b1, b2 = pente(tarif), pente(femme)
s1, s2 = pente(standard(tarif)), pente(standard(femme))
print("Brut :", b1, b2, "rapport", b1 / b2)
print("Standard :", s1, s2, "rapport", s1 / s2)
