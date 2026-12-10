"""Étape 6 (blocs b028 à b032, b038, b039) : la fuite de données et le duo fit / transform."""

import statistics as st
from statistics import mean, median, pstdev

from donnees import sous_titre, titre


def demo_fuite_moyenne():
    """b030 : calculer la moyenne avant de découper laisse fuir le test."""
    tarifs = [7, 8, 13, 26, 9, 33, 8, 512]
    train = tarifs[:6]
    test = tarifs[6:]

    print("test :", test)
    print("moyenne sur tout  :", mean(tarifs))
    print("moyenne sur train :", mean(train))


def comparer_reglages(tous, train):
    """Compare les réglages appris sur tout le fichier (fuite) et sur l'entraînement seul (propre)."""
    def ages(groupe):
        return [p['age'] for p in groupe if p['age'] is not None]

    def tarifs(groupe):
        return [p['fare'] for p in groupe]

    lignes = [
        ("médiane de l'âge", median(ages(tous)), median(ages(train))),
        ('moyenne du tarif', mean(tarifs(tous)), mean(tarifs(train))),
        ('écart-type du tarif', pstdev(tarifs(tous)), pstdev(tarifs(train))),
    ]
    print(f"{'réglage':22}{'sur tout (fuite)':>18}{'sur train (propre)':>20}")
    for nom, a, b in lignes:
        print(f'{nom:22}{a:>18.2f}{b:>20.2f}')


def demo_version_propre():
    """b032 : découper d'abord, apprendre les réglages sur train, les appliquer au test."""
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


def fit(ages):
    """b038 : apprend les réglages (le barème) sur l'entraînement."""
    connus = [a for a in ages if a is not None]
    med = st.median(connus)
    plein = [med if a is None else a for a in ages]
    moy = sum(plein) / len(plein)
    var = sum((a - moy) ** 2 for a in plein) / len(plein)
    return {"med": med, "moy": moy, "ecart": var ** 0.5}


def transform(ages, p):
    """b038 : applique les réglages, sans rien apprendre."""
    plein = [p["med"] if a is None else a for a in ages]
    return [(a - p["moy"]) / p["ecart"] for a in plein]


def demo_fit_transform():
    train = [15, 25, None, 35, 45]
    test = [None, 50]
    p = fit(train)
    print("Réglages :", p)
    print("Train :", transform(train, p))
    print("Test :", transform(test, p))


def demo_bareme_professeure():
    """b039 : un passager arrive seul, on lui applique un barème déjà écrit."""
    p = fit([15, 25, None, 35, 45])
    print('Un nouveau passager arrive seul, âge 41 :', transform([41], p))


def lancer(passagers, train):
    titre('ÉTAPE 6 - La fuite de données (b028 à b032, b038, b039)')
    sous_titre('b028-b029 · Le sujet oublié sur la photocopieuse')
    print('# test vu trop tôt = score gonflé')
    sous_titre('b030 · Standardiser avant de découper = fuite')
    demo_fuite_moyenne()
    sous_titre('Sur le jeu synthétique : réglages calculés sur tout ou sur train')
    comparer_reglages(passagers, train)
    sous_titre('b031-b032 · La version propre : découper, puis préparer')
    demo_version_propre()
    sous_titre('b038 · fit apprend les réglages, transform les applique')
    demo_fit_transform()
    sous_titre('b039 · Le barème de la professeure')
    demo_bareme_professeure()
