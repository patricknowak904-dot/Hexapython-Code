# Exemple 15 — Le SGD ne tient pas en place
# Sortie attendue :
# après x=1 : w = 2.020
# après x=2 : w = 2.058
# après x=3 : w = 1.988
# après x=4 : w = 1.992

xs = [1, 2, 3, 4]
ys = [3, 5, 5, 8]
w = 2.0  # déjà au fond
lr = 0.01
for x, y in zip(xs, ys):
    g = 2 * (w * x - y) * x
    w -= lr * g
    print(f"après x={x} : w = {w:.3f}")
