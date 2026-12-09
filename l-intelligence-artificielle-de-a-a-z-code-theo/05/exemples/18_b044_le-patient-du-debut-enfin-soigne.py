# Exemple 18 — Le patient du début, enfin soigné
# Sortie attendue :
# seuil appris : 4
# par coeur | train 100 % | test 50 %
# regle     | train 100 % | test 88 %

train = [(1, 0), (2, 0), (3, 0), (4, 1),
         (6, 1), (7, 1), (8, 1), (9, 1)]
test = [(1.5, 0), (2.5, 0), (3.5, 0), (4.5, 1),
        (5.5, 1), (6.5, 1), (7.5, 1), (9.5, 0)]

def taux(modele, donnees):
    bons = sum(modele(x) == y for x, y in donnees)
    return 100 * bons / len(donnees)

memoire = dict(train)  # 8 cases
def par_coeur(x):
    return memoire.get(x, 0)

def regle(t):  # 1 seul réglage
    return lambda x: 1 if x >= t else 0

t = max(range(1, 11), key=lambda s: taux(regle(s), train))
print("seuil appris :", t)
modeles = [("par coeur", par_coeur), ("regle", regle(t))]
for nom, m in modeles:
    a, b = taux(m, train), taux(m, test)
    print(f"{nom:9} | train {a:.0f} % | test {b:.0f} %")
