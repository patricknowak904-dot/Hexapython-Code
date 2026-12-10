"""Étape 7 (blocs b033 à b036 et b048) : découper en trois, sans fuite et sans doublon."""

import random

from donnees import sous_titre, titre

PARTS = (0.70, 0.15)  # entraînement, validation ; le reste va au test


def decouper_stratifie(passagers, graine=2024, parts=PARTS):
    """Découpage stratifié avec une graine fixe.

    Survivants et disparus sont coupés séparément, aux mêmes proportions, puis recollés.
    """
    rng = random.Random(graine)
    train, val, test = [], [], []
    for classe in (1, 0):
        groupe = [p for p in passagers if p['survived'] == classe]
        rng.shuffle(groupe)
        n_train = round(len(groupe) * parts[0])
        n_val = round(len(groupe) * parts[1])
        train += groupe[:n_train]
        val += groupe[n_train:n_train + n_val]
        test += groupe[n_train + n_val:]
    return train, val, test


def taux_survie(groupe):
    return 100 * sum(p['survived'] for p in groupe) / len(groupe)


def overlap(a, b):
    """Identifiants présents dans les deux listes à la fois."""
    return sorted(set(a) & set(b))


def verifier_etancheite(train, val, test):
    ids = [[p['id'] for p in g] for g in (train, val, test)]
    return {
        'train-valid': overlap(ids[0], ids[1]),
        'train-test': overlap(ids[0], ids[2]),
        'valid-test': overlap(ids[1], ids[2]),
    }


def demo_melange_fixe():
    """b034 : un mélange reproductible, puis la découpe 70 / 15 / 15."""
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


def demo_stratification():
    """b036 : mêmes proportions de survivants dans les trois groupes."""
    survivants, morts = 342, 549
    s_train = round(survivants * 0.70)
    m_train = round(morts * 0.70)
    s_val = round(survivants * 0.15)
    m_val = round(morts * 0.15)
    s_test = survivants - s_train - s_val
    m_test = morts - m_train - m_val

    groupes = [
        ("train", s_train, m_train),
        ("val", s_val, m_val),
        ("test", s_test, m_test),
    ]
    for nom, s, m in groupes:
        total = s + m
        taux = 100 * s / total
        print(f"{nom:5} : {total} passagers,", end=" ")
        print(f"{taux:.1f} % de survivants")


def demo_etancheite():
    """b048 : le contrôle d'étanchéité révèle deux doublons."""
    train_ids = [1, 2, 3, 5, 8, 13, 21, 34]
    valid_ids = [4, 6, 9, 13]
    test_ids = [7, 10, 21, 40]

    print("train-valid :", overlap(train_ids, valid_ids))
    print("train-test :", overlap(train_ids, test_ids))
    print("valid-test :", overlap(valid_ids, test_ids))


def lancer(train, val, test):
    titre('ÉTAPE 7 - Découper en train / validation / test (b033 à b036, b048)')
    sous_titre('b033 · Répétitions, générale, première')
    print('Entraînement = répétitions, validation = générale, test = soir de la première.')
    sous_titre('b034 · Mélange reproductible puis découpe 70 / 15 / 15')
    demo_melange_fixe()
    sous_titre('b036 · Découpage stratifié (calcul des effectifs)')
    demo_stratification()
    sous_titre('Découpage stratifié réel du jeu synthétique (graine fixe)')
    for nom, groupe in (('train', train), ('val', val), ('test', test)):
        print(f'{nom:5} : {len(groupe)} passagers, {taux_survie(groupe):.1f} % de survivants')
    sous_titre('b048 · Contrôle d\u2019étanchéité')
    demo_etancheite()
    print('Sur notre vrai découpage :')
    for nom, communs in verifier_etancheite(train, val, test).items():
        print(f'{nom} : {communs}')
