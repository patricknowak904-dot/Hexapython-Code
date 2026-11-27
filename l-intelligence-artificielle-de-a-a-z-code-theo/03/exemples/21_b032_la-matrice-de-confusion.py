# Exemple 21 — La matrice de confusion
# Sortie attendue :
# VP = 3 | FN = 1
# FP = 1 | VN = 5

reel   = [1, 1, 1, 0, 0, 0, 0, 1, 0, 0]
predit = [1, 0, 1, 0, 1, 0, 0, 1, 0, 0]
vp = fp = fn = vn = 0
for r, p in zip(reel, predit):
    if r == 1 and p == 1:
        vp += 1
    elif r == 0 and p == 1:
        fp += 1
    elif r == 1 and p == 0:
        fn += 1
    else:
        vn += 1
print("VP =", vp, "| FN =", fn)
print("FP =", fp, "| VN =", vn)
