"""Étape 3 (blocs b013 à b016) : repérer et apprivoiser les valeurs aberrantes."""

import math
from statistics import mean, median, quantiles

from donnees import REFERENCE_VRAI, sous_titre, titre


def seuils_iqr(valeurs, k=1.5):
    """Règle des quartiles : est suspect ce qui sort de [Q1 - k·écart ; Q3 + k·écart]."""
    q1, _, q3 = quantiles(valeurs, n=4)
    ecart = q3 - q1
    return q1 - k * ecart, q3 + k * ecart


def ecreter(valeurs, haut):
    """Écrêtage : tout ce qui dépasse le seuil est ramené au seuil."""
    return [min(v, haut) for v in valeurs]


def tasser_log(valeurs):
    """log1p tasse les grandes valeurs sans changer leur ordre et accepte zéro."""
    return [math.log1p(v) for v in valeurs]


def nettoyer_ages_impossibles(ages, maxi=110):
    """Une faute de saisie (âge négatif, 250 ans...) est traitée comme un trou."""
    return [a if a is not None and 0 < a <= maxi else None for a in ages]


def demo_bus():
    """b013 : un milliardaire monte dans le bus."""
    revenus = [2000] * 20
    print(f'20 passagers      : moyenne {mean(revenus):,.0f} €, médiane {median(revenus):,.0f} €')
    revenus.append(1_000_000_000)
    print(f'+ 1 milliardaire  : moyenne {mean(revenus):,.0f} €, médiane {median(revenus):,.0f} €')


def demo_quartiles():
    """b014 : la règle des quartiles sur onze tarifs."""
    prix = [7, 71, 8, 53, 8, 8, 52, 21, 11, 30, 512]
    q1, q2, q3 = quantiles(prix, n=4)
    ecart = q3 - q1
    haut = q3 + 1.5 * ecart
    print("Q1 :", q1, "| Q3 :", q3)
    print("Seuil haut :", haut)
    aberrants = [p for p in prix if p > haut]
    print("Aberrants :", aberrants)


def demo_ecretage_log():
    """b015 : deux outils doux pour les valeurs rares mais vraies."""
    prix = [7, 71, 8, 53, 8, 8, 52, 21, 11, 30, 512]
    haut = 120.5
    ecretes = [min(p, haut) for p in prix]
    print("Écrêtés :", ecretes)
    tasses = [round(math.log1p(p), 1) for p in prix]
    print("Log :", tasses)


def demo_fautes_de_saisie():
    ages = [22, 250, -3, 40, None]
    print('Avant :', ages)
    print('Après :', nettoyer_ages_impossibles(ages), '(les fautes deviennent des trous)')


def demo_synthetique(passagers):
    tarifs = [p['fare'] for p in passagers]
    print(f'Tarif médian : {median(tarifs):.2f} | moyen : {mean(tarifs):.2f} | max : {max(tarifs):.2f}')
    print(f"(vrai fichier : {REFERENCE_VRAI['mediane_tarif']} | {REFERENCE_VRAI['moyenne_tarif']} "
          f"| {REFERENCE_VRAI['max_tarif']})")
    _, haut = seuils_iqr(tarifs)
    suspects = [t for t in tarifs if t > haut]
    print(f'Seuil haut (Q3 + 1,5 × écart) : {haut:.2f} → {len(suspects)} billets signalés')
    print('Les plus chers :', sorted(set(suspects), reverse=True)[:5])
    nuls = sum(1 for t in tarifs if t == 0)
    print(f"Billets à zéro : {nuls} (vrai fichier : {REFERENCE_VRAI['tarifs_nuls']})")
    try:
        math.log(0)
    except ValueError as erreur:
        print('math.log(0) ->', erreur, '| math.log1p(0) =', math.log1p(0))


def lancer(passagers):
    titre('ÉTAPE 3 - Les valeurs aberrantes (b013 à b016)')
    sous_titre('b013 · Le milliardaire dans le bus')
    demo_bus()
    sous_titre('b014 · La règle des quartiles')
    demo_quartiles()
    sous_titre('b015 · Écrêter ou tasser, plutôt que supprimer')
    demo_ecretage_log()
    demo_fautes_de_saisie()
    sous_titre('Sur le jeu synthétique')
    demo_synthetique(passagers)
    sous_titre('b016 · Point d\u2019étape')
    print('Âge : trous bouchés par la médiane. Cabine : oui ou non. Tarifs extrêmes : apprivoisés.')
    print('Mais la médiane et les seuils ont été calculés sur TOUS les passagers : gardez ce détail en tête.')
