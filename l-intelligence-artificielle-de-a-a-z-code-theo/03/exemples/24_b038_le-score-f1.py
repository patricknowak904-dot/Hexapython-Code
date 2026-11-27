# Exemple 24 — Le score F1
# Sortie attendue :
# équilibré  moyenne=0.70  F1=0.69
# extrême    moyenne=0.51  F1=0.04

def f1(p, r):
    if p + r == 0:
        return 0.0
    return 2 * p * r / (p + r)

cas = [("équilibré", 0.80, 0.60), ("extrême", 1.00, 0.02)]
for nom, p, r in cas:
    moyenne = (p + r) / 2
    print(f"{nom:<10} moyenne={moyenne:.2f}",
          f" F1={f1(p, r):.2f}")
