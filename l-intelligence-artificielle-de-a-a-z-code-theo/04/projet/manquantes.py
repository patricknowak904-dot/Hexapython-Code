"""Étape 2 (blocs b009 à b012) : les trois remèdes aux valeurs manquantes."""

from statistics import mean, median

from donnees import REFERENCE_VRAI, sous_titre, titre


def lignes_completes(passagers, colonnes):
    """Équivalent de df.dropna(subset=colonnes) : garde les lignes sans trou."""
    return [p for p in passagers if all(p[c] is not None for c in colonnes)]


def cabine_connue(passager):
    """Transforme la colonne cabine (77 % de trous) en une simple question : oui ou non ?"""
    return int(passager['cabin'] is not None)


def imputer(valeurs, remplacement):
    """Remplace chaque None par une valeur plausible (ici, la médiane)."""
    return [remplacement if v is None else v for v in valeurs]


def indicateur_manquant(valeurs):
    """Colonne qui retient où étaient les trous : 1 pour une valeur inventée, 0 sinon."""
    return [int(v is None) for v in valeurs]


def demo_dropna():
    """b010 : la solution brutale, sur huit passagers."""
    passagers = [
        {"age": 22, "cabine": None, "port": "S"},
        {"age": 38, "cabine": "C85", "port": "C"},
        {"age": 26, "cabine": None, "port": "S"},
        {"age": 35, "cabine": "C123", "port": "S"},
        {"age": 35, "cabine": None, "port": "S"},
        {"age": None, "cabine": None, "port": "Q"},
        {"age": 54, "cabine": "E46", "port": "S"},
        {"age": 2, "cabine": None, "port": "S"},
    ]
    complets = [p for p in passagers
                if None not in p.values()]
    avec_age = [p for p in passagers
                if p["age"] is not None]
    print("Au départ :", len(passagers))
    print("Lignes complètes :", len(complets))
    print("Avec un âge :", len(avec_age))


def demo_dropna_synthetique(passagers):
    complets = lignes_completes(passagers, ['age', 'cabin', 'embarked'])
    avec_age = lignes_completes(passagers, ['age'])
    print(f'Jeu synthétique : {len(passagers)} → {len(complets)} lignes complètes, '
          f'{len(avec_age)} avec un âge')
    print(f"Vrai fichier    : {REFERENCE_VRAI['passagers']} → {REFERENCE_VRAI['lignes_completes']} "
          f"lignes complètes, {REFERENCE_VRAI['avec_age']} avec un âge")
    perdus = len(passagers) - len(complets)
    print(f'dropna() sur toutes les colonnes jette {100 * perdus / len(passagers):.0f} % des passagers.')


def demo_cabine(passagers):
    """b011 : la colonne cabine est presque vide, mais « cabine connue » informe."""
    n = len(passagers)
    vides = sum(1 - cabine_connue(p) for p in passagers)
    print(f'Cabines vides : {vides}/{n} ({100 * vides / n:.0f} %)')
    for classe in (1, 2, 3):
        groupe = [p for p in passagers if p['pclass'] == classe]
        connues = sum(cabine_connue(p) for p in groupe)
        print(f'  classe {classe} : cabine connue pour {100 * connues / len(groupe):.0f} % des passagers')
    for valeur, libelle in ((1, 'cabine connue  '), (0, 'cabine inconnue')):
        groupe = [p for p in passagers if cabine_connue(p) == valeur]
        taux = 100 * sum(p['survived'] for p in groupe) / len(groupe)
        print(f'  {libelle} : {taux:.0f} % de survie ({len(groupe)} passagers)')


def demo_imputation():
    """b012 : imputation par la médiane et colonne indicatrice."""
    ages = [22, 38, 26, 35, 35, None, 54, 2]
    connus = [a for a in ages if a is not None]
    print("Moyenne :", round(mean(connus), 1))
    print("Médiane :", median(connus))
    med = median(connus)
    remplis = [med if a is None else a for a in ages]
    manquant = [int(a is None) for a in ages]
    print(remplis)
    print(manquant)


def demo_imputation_synthetique(passagers):
    ages = [p['age'] for p in passagers]
    connus = [a for a in ages if a is not None]
    med = median(connus)
    print(f"Jeu synthétique : moyenne {mean(connus):.1f} ans, médiane {med} ans "
          f"(vrai fichier : médiane {REFERENCE_VRAI['mediane_age']} ans)")
    remplis = imputer(ages, med)
    manquant = indicateur_manquant(ages)
    print(f'Après imputation : {sum(1 for a in remplis if a is None)} trou, '
          f'{sum(manquant)} âges inventés et signalés')
    for classe in (1, 2, 3):
        groupe = [p for p in passagers if p['pclass'] == classe]
        part = 100 * sum(1 for p in groupe if p['age'] is None) / len(groupe)
        print(f'  classe {classe} : âge manquant pour {part:.0f} % des passagers')
    print('Attention : cette médiane vient des 891 passagers... on y revient avec la fuite de données.')


def lancer(passagers):
    titre('ÉTAPE 2 - Les valeurs manquantes (b009 à b012)')
    print('Trois remèdes : supprimer les lignes, supprimer la colonne, ou imputer.')
    sous_titre('b010 · Option 1 : jeter les lignes trouées (dropna)')
    demo_dropna()
    demo_dropna_synthetique(passagers)
    sous_titre('b011 · Option 2 : sacrifier la colonne cabine, mais garder « cabine connue »')
    demo_cabine(passagers)
    sous_titre('b012 · Option 3 : imputer par la médiane, plus une colonne indicatrice')
    demo_imputation()
    demo_imputation_synthetique(passagers)
