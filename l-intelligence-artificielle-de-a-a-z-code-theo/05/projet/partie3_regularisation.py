"""Partie 3 - La régularisation L1 / L2 (blocs b018 à b024 et b038)."""


def demo_penalite_l2():
    """b019 : coût total = erreur + pénalité ; le classement s'inverse."""
    def mse(erreurs):
        return sum(e * e for e in erreurs) / len(erreurs)

    def penalite_l2(poids, lam):
        return lam * sum(w * w for w in poids)

    sage = [1.0, 0.5]
    fou = [1.0, 12.0, -9.0, 4.0]
    err_sage = [0.2, -0.1, 0.1, -0.2]
    err_fou = [0.0, 0.0, 0.0, 0.0]

    lam = 0.1
    for nom, w, e in [("sage", sage, err_sage),
                      ("fou", fou, err_fou)]:
        total = mse(e) + penalite_l2(w, lam)
        print(nom, round(mse(e), 3), round(total, 3))


def demo_poids_ridge():
    """b021 : lambda s'ajoute au dénominateur et fait rétrécir le poids."""
    xs = [1, 2, 3, 4]
    ys = [2, 4, 6, 8]
    sxy = sum(x * y for x, y in zip(xs, ys))
    sxx = sum(x * x for x in xs)

    def poids_ridge(lam):
        # (dans l'épisode, la faute de frappe "lamb" donnait un NameError)
        return sxy / (sxx + lam)

    for lam in [0, 10, 30, 90]:
        print(f"lambda={lam} -> poids={poids_ridge(lam)}")


def poids_l2(sxy, sxx, lam):
    """Poids optimal avec pénalité L2 (ridge)."""
    return sxy / (sxx + lam)


def poids_l1(sxy, sxx, lam):
    """Poids optimal avec pénalité L1 (lasso) : un seuil, puis un retrait fixe."""
    if abs(sxy) <= lam / 2:
        return 0.0
    signe = 1 if sxy > 0 else -1
    return (sxy - signe * lam / 2) / sxx


# (variable, somme x*y, somme x*x) : variables supposées indépendantes
VARIABLES = [("x", 60.0, 30.0),
             ("x^3", 8.0, 30.0),
             ("x^4", -4.0, 30.0)]


def demo_l1_l2():
    """b023 : L2 rabote les poids parasites, L1 les éteint."""
    lam = 20.0
    for nom, sxy, sxx in VARIABLES:
        l2 = round(poids_l2(sxy, sxx, lam), 2)
        l1 = round(poids_l1(sxy, sxx, lam), 2)
        print(nom, "L2 =", l2, "| L1 =", l1)


def poids_elastic_net(sxy, sxx, lam1, lam2):
    """Elastic net : seuil de L1 au numérateur, lambda de L2 au dénominateur."""
    if abs(sxy) <= lam1 / 2:
        return 0.0
    signe = 1 if sxy > 0 else -1
    return (sxy - signe * lam1 / 2) / (sxx + lam2)


def demo_elastic_net():
    """b024 : on additionne simplement les deux pénalités."""
    lam1, lam2 = 20.0, 20.0
    for nom, sxy, sxx in VARIABLES:
        w = round(poids_elastic_net(sxy, sxx, lam1, lam2), 2)
        print(f"{nom:4} elastic net = {w}")
    print("Le tri de L1 et la douceur de L2 dans un seul modèle.")


def ridge(xs, ys, lam):
    """Régression L2 à un poids, sans terme constant."""
    sxy = sum(x * y for x, y in zip(xs, ys))
    sxx = sum(x * x for x in xs)
    return sxy / (sxx + lam)


def standardiser(valeurs):
    """Centre et réduit une liste : moyenne 0, écart-type 1."""
    m = sum(valeurs) / len(valeurs)
    e = (sum((v - m) ** 2 for v in valeurs) / len(valeurs)) ** 0.5
    return [(v - m) / e for v in valeurs], m, e


def demo_unites():
    """b038 : le même lambda punit fort ou pas du tout selon l'unité."""
    pousse = [2, 4, 6]  # cm gagnés
    litres = [1, 2, 3]
    millilitres = [1000, 2000, 3000]
    lam = 14

    w_l = ridge(litres, pousse, lam)
    w_ml = ridge(millilitres, pousse, lam)
    print(f"en litres      : {w_l * 4:.2f} cm")
    print(f"en millilitres : {w_ml * 4000:.2f} cm")

    # Le remède : standardiser avant de régulariser (cf. épisode 4)
    print("Après standardisation (même lambda = 14) :")
    moy_y = sum(pousse) / len(pousse)
    y_centre = [y - moy_y for y in pousse]
    for nom, xs, x_nouveau in [("litres", litres, 4),
                               ("millilitres", millilitres, 4000)]:
        z, m, e = standardiser(xs)
        w = ridge(z, y_centre, lam)
        prediction = moy_y + w * (x_nouveau - m) / e
        print(f"  {nom:12}: {prediction:.2f} cm")
    print("La pénalité agit désormais pareil, quelle que soit l'unité.")
