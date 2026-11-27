# Exemple 8 — MSE contre moins logarithme
# Sortie attendue :
# p=0.9  MSE=0.010  CE=0.105
# p=0.5  MSE=0.250  CE=0.693
# p=0.1  MSE=0.810  CE=2.303
# p=0.01  MSE=0.980  CE=4.605

import math
for p in [0.9, 0.5, 0.1, 0.01]:
    mse = (1 - p) ** 2
    ce = -math.log(p)
    print(f"p={p}  MSE={mse:.3f}  CE={ce:.3f}")
