# Exemple 13 — Chaque exemple a son avis
# Sortie attendue :
# exemple x=1 : gradient -2.0
# exemple x=2 : gradient -4.0
# exemple x=3 : gradient +6.0
# exemple x=4 : gradient +0.0
# moyenne du lot : +0.0

xs = [1, 2, 3, 4]
ys = [3, 5, 5, 8]
w = 2.0  # le fond de la cuvette
grads = []
for x, y in zip(xs, ys):
    g = 2 * (w * x - y) * x
    grads.append(g)
    print(f"exemple x={x} : gradient {g:+.1f}")
moy = sum(grads) / len(grads)
print(f"moyenne du lot : {moy:+.1f}")
