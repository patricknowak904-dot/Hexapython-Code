# Exemple 3 — Le gradient : deux pentes d'un coup
# Sortie attendue :
# 28
# (8, 12)

def cout(a, b):
    return a**2 + 3 * b**2

def gradient(a, b):
    da = 2 * a
    db = 6 * b
    return da, db

print(cout(4, 2))
print(gradient(4, 2))
