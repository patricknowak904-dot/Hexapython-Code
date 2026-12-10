# Exemple 18 — Apprendre sur train, appliquer au test
# Sortie attendue :
# réglages : 27 28 12.39
# test préparé : [-0.08, -1.13, 2.42]

from statistics import mean, median, pstdev

train = [22, 38, 26, None, 35, 47, 2, 27]
test = [None, 14, 58]

connus = [a for a in train if a is not None]
mediane = median(connus)
train = [mediane if a is None else a for a in train]
mu = mean(train)
sigma = pstdev(train)

def preparer(ages):
    ages = [mediane if a is None else a for a in ages]
    return [round((a - mu) / sigma, 2) for a in ages]

print("réglages :", mediane, mu, round(sigma, 2))
print("test préparé :", preparer(test))
