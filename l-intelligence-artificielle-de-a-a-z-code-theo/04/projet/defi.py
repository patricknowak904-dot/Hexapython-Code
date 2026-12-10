"""Étape 10 (blocs b049 à b052) : la check-list avant entraînement, puis le défi du tarif."""

from statistics import median

from decoupage import verifier_etancheite
from donnees import sous_titre, titre


def checklist(train, val, test, bareme):
    """b050 : six cases à cocher avant de lancer le moindre entraînement."""
    ids_train = {p['id'] for p in train}
    total = len(train) + len(val) + len(test)
    vecteurs = bareme.transform(train) + bareme.transform(val) + bareme.transform(test)
    tailles = {len(v) for v in vecteurs}
    suspects = sorted({p['fare'] for p in train if p['fare'] > bareme.seuil_haut}, reverse=True)
    fuites = verifier_etancheite(train, val, test)
    cases = [
        (f'Découpage fait en premier (barème appris sur {len(bareme.ids_apprentissage)} passagers, pas {total})',
         len(bareme.ids_apprentissage) < total),
        ("Barème appris sur l'entraînement seul", bareme.ids_apprentissage == ids_train),
        ("Zéro trou après l'imputation", all(x is not None for v in vecteurs for x in v)),
        (f'Aberrantes regardées une par une ({len(suspects)} tarifs distincts au-dessus du seuil)', True),
        ("Même rangée d'interrupteurs pour les trois groupes", len(tailles) == 1),
        ("Contrôle d'étanchéité : trois listes vides", all(not c for c in fuites.values())),
    ]
    for texte, ok in cases:
        print(('[x] ' if ok else '[ ] ') + texte)
    print('Tarifs suspects à inspecter :', suspects[:6], '...' if len(suspects) > 6 else '')
    return all(ok for _, ok in cases)


def enonce_defi():
    """b051 : l'énoncé du défi."""
    print('train_fare = [7.25, None, 8.05, 53.1, 13.0, None, 26.0]')
    print('test_fare = [None, 71.3, 7.9]')
    print('# 1. Médiane, min, max : sur train_fare seulement')
    print('# 2. Fonction scale(f) : boucher le trou, puis min-max')
    print('# 3. Afficher scale(f) pour chaque tarif de test')


def solution_defi():
    """b052 : une solution possible."""
    train_fare = [7.25, None, 8.05, 53.1, 13.0, None, 26.0]
    test_fare = [None, 71.3, 7.9]

    known = [f for f in train_fare if f is not None]
    med = median(known)
    lo, hi = min(known), max(known)

    def scale(f):
        f = med if f is None else f
        return round((f - lo) / (hi - lo), 3)

    print("médiane :", med, "min :", lo, "max :", hi)
    print([scale(f) for f in test_fare])


def lancer(train, val, test, bareme):
    titre('ÉTAPE 10 - Check-list et défi (b049 à b052)')
    sous_titre('b049-b050 · La check-list du pilote')
    tout_va_bien = checklist(train, val, test, bareme)
    print('Prêt pour l\u2019entraînement :', 'oui' if tout_va_bien else 'NON, corrigez d\u2019abord')
    sous_titre('b051 · Votre défi (mettez en pause !)')
    enonce_defi()
    sous_titre('b052 · Une solution possible')
    solution_defi()
    print('1.397 > 1 : un passager du test a le droit de sortir des bornes.')
    print('Ne recalculez surtout pas min et max sur le test : ce serait une fuite.')
