# Exemple 8 — Apprivoiser les géants sans les supprimer
# Sortie attendue :
# Écrêtés : [7, 71, 8, 53, 8, 8, 52, 21, 11, 30, 120.5]
# Log : [2.1, 4.3, 2.2, 4.0, 2.2, 2.2, 4.0, 3.1, 2.5, 3.4, 6.2]

import math
prix = [7, 71, 8, 53, 8, 8, 52, 21, 11, 30, 512]
haut = 120.5
ecretes = [min(p, haut) for p in prix]
print("Écrêtés :", ecretes)
tasses = [round(math.log1p(p), 1) for p in prix]
print("Log :", tasses)
