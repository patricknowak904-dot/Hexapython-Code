# Exemple 2 — Degré 0, 1 et 4 face au test
# Sortie attendue :
# degré 0 | train : 8.56 | test : 5.04
# degré 1 | train : 0.56 | test : 0.04
# degré 4 | train : 0.0 | test : 1.8

# Trois modèles, du plus raide au plus souple
xs = [0, 1, 2, 3, 4]
ys = [1, 4, 4, 8, 9]
xt = [0.5, 1.5, 2.5, 3.5]
yt = [2, 4, 6, 8]

def constante(x):
    return sum(ys) / len(ys)

def droite(x):
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    den = sum((a - mx) ** 2 for a in xs)
    pente = num / den
    return pente * x + (my - pente * mx)

def polynome(x):
    total = 0
    for k in range(len(xs)):
        terme = ys[k]
        for j in range(len(xs)):
            if j != k:
                terme *= (x - xs[j]) / (xs[k] - xs[j])
        total += terme
    return total

def erreur(f, X, Y):
    carres = [(f(a) - b) ** 2 for a, b in zip(X, Y)]
    return round(sum(carres) / len(carres), 2)

modeles = {"degré 0": constante, "degré 1": droite,
           "degré 4": polynome}
for nom, f in modeles.items():
    print(nom, "| train :", erreur(f, xs, ys),
          "| test :", erreur(f, xt, yt))
