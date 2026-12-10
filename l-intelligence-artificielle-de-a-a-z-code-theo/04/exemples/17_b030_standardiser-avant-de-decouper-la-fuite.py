# Exemple 17 — Standardiser avant de découper : la fuite
# Sortie attendue :
# test : [8, 512]
# moyenne sur tout  : 77
# moyenne sur train : 16

from statistics import mean

tarifs = [7, 8, 13, 26, 9, 33, 8, 512]
train = tarifs[:6]
test = tarifs[6:]

print("test :", test)
print("moyenne sur tout  :", mean(tarifs))
print("moyenne sur train :", mean(train))
