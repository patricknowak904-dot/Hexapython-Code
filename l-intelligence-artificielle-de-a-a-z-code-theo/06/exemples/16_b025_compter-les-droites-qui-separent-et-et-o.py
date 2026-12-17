# Exemple 16 — Compter les droites qui séparent ET et OU
# Sortie attendue :
# ET : 20 droites sur 729
# OU : 30 droites sur 729

def separe(table, w1, w2, b):
    for (a, c), y in table.items():
        if (1 if w1*a + w2*c + b > 0 else 0) != y:
            return False
    return True

ET = {(0,0): 0, (0,1): 0, (1,0): 0, (1,1): 1}
OU = {(0,0): 0, (0,1): 1, (1,0): 1, (1,1): 1}
crans = [k / 2 for k in range(-4, 5)]
for nom, table in (("ET", ET), ("OU", OU)):
    n = sum(separe(table, w1, w2, b)
            for w1 in crans for w2 in crans for b in crans)
    print(nom, ":", n, "droites sur", len(crans)**3)
