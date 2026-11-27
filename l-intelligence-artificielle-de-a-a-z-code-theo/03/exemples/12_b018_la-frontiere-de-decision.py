# Exemple 12 — La frontière de décision
# Sortie attendue :
# 4 SSSSSSSS
# 3 SSSSSSSS
# 2 ..SSSSSS
# 1 ....SSSS
# 0 ......SS
#   01234567

w1, w2, b = 1, 2, -6   # exclamations, liens, biais

for liens in range(4, -1, -1):
    ligne = ""
    for excl in range(8):
        z = w1 * excl + w2 * liens + b
        ligne += "S" if z >= 0 else "."
    print(liens, ligne)
print("  " + "".join(str(e) for e in range(8)))
