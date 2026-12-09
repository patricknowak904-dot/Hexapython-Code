# Exemple 19 — Trois modèles, trois diagnostics
# Sortie attendue :
# toujours 1 | train  62 % | test  50 %
# par coeur  | train 100 % | test  50 %
# seuil 4    | train 100 % | test  88 %

train = [(1, 0), (2, 0), (3, 0), (4, 1),
         (6, 1), (7, 1), (8, 1), (9, 1)]
test = [(1.5, 0), (2.5, 0), (3.5, 0), (4.5, 1),
        (5.5, 1), (6.5, 1), (7.5, 1), (9.5, 0)]

def taux(modele, donnees):
    bons = sum(modele(x) == y for x, y in donnees)
    return 100 * bons / len(donnees)

memoire = dict(train)
modeles = {
    "toujours 1": lambda x: 1,
    "par coeur": lambda x: memoire.get(x, 0),
    "seuil 4": lambda x: 1 if x >= 4 else 0,
}
for nom, m in modeles.items():
    a, b = taux(m, train), taux(m, test)
    print(f"{nom:10} | train {a:3.0f} % | test {b:3.0f} %")
