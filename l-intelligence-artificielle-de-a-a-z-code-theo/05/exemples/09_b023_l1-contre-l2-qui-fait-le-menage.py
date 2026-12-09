# Exemple 9 — L1 contre L2 : qui fait le ménage ?
# Sortie attendue :
# x L2 = 1.2 | L1 = 1.67
# x^3 L2 = 0.16 | L1 = 0.0
# x^4 L2 = -0.08 | L1 = 0.0

def poids_l2(sxy, sxx, lam):
    return sxy / (sxx + lam)

def poids_l1(sxy, sxx, lam):
    if abs(sxy) <= lam / 2:
        return 0.0
    signe = 1 if sxy > 0 else -1
    return (sxy - signe * lam / 2) / sxx

# (variable, somme x*y, somme x*x)
variables = [("x", 60.0, 30.0),
             ("x^3", 8.0, 30.0),
             ("x^4", -4.0, 30.0)]
lam = 20.0
for nom, sxy, sxx in variables:
    l2 = round(poids_l2(sxy, sxx, lam), 2)
    l1 = round(poids_l1(sxy, sxx, lam), 2)
    print(nom, "L2 =", l2, "| L1 =", l1)
