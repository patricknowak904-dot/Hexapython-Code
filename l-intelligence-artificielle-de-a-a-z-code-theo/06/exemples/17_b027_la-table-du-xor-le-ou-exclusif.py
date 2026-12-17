# Exemple 17 — La table du XOR, le « ou exclusif »
# Sortie attendue :
# 0 0 -> 0
# 0 1 -> 1
# 1 0 -> 1
# 1 1 -> 0

def xor(a, b):
    return 1 if a != b else 0

for a in (0, 1):
    for b in (0, 1):
        print(a, b, "->", xor(a, b))
