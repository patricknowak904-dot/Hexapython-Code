# Exemple 28 — Solution : un score au-dessus de un
# Sortie attendue :
# médiane : 13.0 min : 7.25 max : 53.1
# [0.125, 1.397, 0.014]

from statistics import median

train_fare = [7.25, None, 8.05, 53.1, 13.0, None, 26.0]
test_fare = [None, 71.3, 7.9]

known = [f for f in train_fare if f is not None]
med = median(known)
lo, hi = min(known), max(known)

def scale(f):
    f = med if f is None else f
    return round((f - lo) / (hi - lo), 3)

print("médiane :", med, "min :", lo, "max :", hi)
print([scale(f) for f in test_fare])
