# Exemple 19 — Train, validation, test
# Sortie attendue :
# train : 623
# val   : 133
# test  : 135
# passagers en double : 0

n = 891
ordre = sorted(range(n), key=lambda i: (i * 400) % n)

n_train = int(n * 0.70)
n_val = int(n * 0.15)
train = ordre[:n_train]
val = ordre[n_train:n_train + n_val]
test = ordre[n_train + n_val:]

print("train :", len(train))
print("val   :", len(val))
print("test  :", len(test))

doublons = set(train) & set(val)
doublons |= set(train) & set(test)
doublons |= set(val) & set(test)
print("passagers en double :", len(doublons))
