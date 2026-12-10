"""Étape 1 (blocs b003 à b008) : regarder les données avant de toucher à quoi que ce soit."""

import csv
import io
import statistics as st

from donnees import EXTRAIT_CSV, REFERENCE_VRAI, sous_titre, titre

COLONNES = ['survived', 'pclass', 'name', 'sex', 'age',
            'ticket', 'fare', 'cabin', 'embarked']


def demo_pandas(passagers):
    """b003 : les commandes réflexes de pandas, si pandas est installé."""
    try:
        import pandas as pd
    except ImportError:
        print("pandas n'est pas installé : on enchaîne directement en Python pur.")
        print('Réflexes à retenir : df.shape, df.head(), df.info(), df.isna().sum(), df.describe()')
        return
    # Dans la vidéo : df = pd.read_csv('titanic.csv'). Ici, on part du jeu synthétique.
    df = pd.DataFrame(passagers).drop(columns=['id'])
    print(df.shape)
    print(df.head())
    df.info()
    print(df.isna().sum())
    print(df.describe())


def lire_extrait():
    """b004 : chaque ligne du CSV devient un dictionnaire {colonne: texte}."""
    return list(csv.DictReader(io.StringIO(EXTRAIT_CSV)))


def compter_cases_vides(rows):
    """Compte, colonne par colonne, les cases qui valent une chaîne vide."""
    resultat = {}
    for col in rows[0]:
        vides = sum(1 for r in rows if r[col] == '')
        if vides:
            resultat[col] = vides
    return resultat


def demo_extrait():
    rows = lire_extrait()
    print(len(rows), 'passagers')
    for col, vides in compter_cases_vides(rows).items():
        print(col, ':', vides, 'manquant(s)')
    # Une case vide est un texte valide... jusqu'à la conversion en nombre.
    try:
        ages = [float(r['age']) for r in rows]
        print('Âge moyen :', st.mean(ages))
    except ValueError as erreur:
        print('Âge moyen impossible ->', erreur)


def compter_manquants(passagers):
    """Équivalent de df.isna().sum() sur notre liste de dictionnaires."""
    return {col: sum(1 for p in passagers if p[col] is None) for col in COLONNES}


def demo_manquants_synthetique(passagers):
    """b005 : l'ampleur des trous, colonne par colonne."""
    n = len(passagers)
    manquants = compter_manquants(passagers)
    cles_ref = {'age': 'age_manquants', 'cabin': 'cabine_manquantes',
                'embarked': 'port_manquants'}
    print(f"{'colonne':10}{'synthétique':>13}{'part':>8}{'vrai fichier':>14}")
    for col in COLONNES:
        if manquants[col]:
            ref = REFERENCE_VRAI.get(cles_ref.get(col, ''), '?')
            part = 100 * manquants[col] / n
            print(f'{col:10}{manquants[col]:>13}{part:>7.1f}%{ref:>14}')


def demo_echelles(passagers):
    """b006 : des mots au lieu de nombres, et des échelles qui ne se parlent pas."""
    ages = [p['age'] for p in passagers if p['age'] is not None]
    tarifs = [p['fare'] for p in passagers]
    sexes = sorted({p['sex'] for p in passagers})
    print(f'age  : {min(ages)} → {max(ages)}')
    print(f'fare : {min(tarifs)} → {max(tarifs)}')
    print('sex  :', ' / '.join(repr(s) for s in sexes))
    print('embarked :', sorted({p['embarked'] for p in passagers if p['embarked']}))


def demo_describe_tarifs():
    """b008 : describe() refait à la main sur les huit tarifs de l'extrait."""
    fares = [7.25, 71.28, 7.92, 8.46,
             13.0, 80.0, 512.33, 21.08]
    print('min    :', min(fares))
    print('max    :', max(fares))
    print('moyenne:', round(st.mean(fares)))
    print('médiane:', round(st.median(fares)))


def demo_describe_synthetique(passagers):
    tarifs = [p['fare'] for p in passagers]
    print(f'Jeu synthétique : min {min(tarifs)}, max {max(tarifs)}, '
          f'moyenne {st.mean(tarifs):.2f}, médiane {st.median(tarifs):.2f}')
    print('La moyenne est tirée vers le haut par quelques billets très chers.')


def lancer(passagers):
    titre('ÉTAPE 1 - Regarder avant de toucher (b003 à b008)')
    sous_titre('b003 · Les commandes réflexes de pandas')
    demo_pandas(passagers)
    sous_titre('b004 · Huit vrais passagers lus avec le module csv')
    demo_extrait()
    sous_titre('b005 · Les trous du fichier complet')
    demo_manquants_synthetique(passagers)
    sous_titre('b006 · Du texte et des échelles très différentes')
    demo_echelles(passagers)
    sous_titre('b008 · Moyenne contre médiane sur les tarifs')
    demo_describe_tarifs()
    demo_describe_synthetique(passagers)
