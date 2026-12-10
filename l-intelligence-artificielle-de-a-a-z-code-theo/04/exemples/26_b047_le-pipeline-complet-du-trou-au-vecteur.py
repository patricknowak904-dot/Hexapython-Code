# Exemple 26 — Le pipeline complet, du trou au vecteur
# Sortie attendue :
# barème : 30.5 29.75 13.82
# ports : ['C', 'Q', 'S']
# [0.05, 0, 1, 0]
# [0.02, 0, 0, 1]

from statistics import median, mean, pstdev

train_age = [22, None, 38, 26, 35, None, 54, 2]
train_port = ["S", "C", "C", "S", "Q", "S", "S", "C"]
test_age = [None, 30]
test_port = ["Q", "S"]

# Le barème : appris sur l'entraînement seul
known = [a for a in train_age if a is not None]
med = median(known)
filled = [med if a is None else a for a in train_age]
mu = mean(filled)
sigma = pstdev(filled)
ports = sorted(set(train_port))

# Le même barème, appliqué à n'importe qui
def prepare(age, port):
    age = med if age is None else age
    z = round((age - mu) / sigma, 2)
    onehot = [int(port == p) for p in ports]
    return [z] + onehot

print("barème :", med, round(mu, 2), round(sigma, 2))
print("ports :", ports)
for a, p in zip(test_age, test_port):
    print(prepare(a, p))
