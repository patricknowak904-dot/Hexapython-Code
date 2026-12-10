"""Étape 5 (blocs b022 à b027) : remettre toutes les colonnes au même volume."""

import math
import statistics

from donnees import sous_titre, titre


def reglages_minmax(valeurs):
    return min(valeurs), max(valeurs)


def appliquer_minmax(valeurs, mini, maxi):
    """(x - min) / (max - min) : tout tient entre 0 et 1... sur les données de réglage."""
    return [(v - mini) / (maxi - mini) for v in valeurs]


def reglages_zscore(valeurs):
    return statistics.mean(valeurs), statistics.pstdev(valeurs)


def appliquer_zscore(valeurs, moy, ecart):
    """(x - moyenne) / écart-type : 0 = la moyenne, 1 = un écart-type au-dessus."""
    return [(v - moy) / ecart for v in valeurs]


def demo_minmax_ages():
    """b023 : la normalisation min-max sur huit âges."""
    ages = [22, 38, 26, 35, 54, 2, 27, 14]
    mini, maxi = min(ages), max(ages)
    norm = [(a - mini) / (maxi - mini) for a in ages]
    print([round(x, 2) for x in norm])


def demo_minmax_tarifs():
    """b024 : le talon d'Achille de la min-max, les valeurs aberrantes."""
    tarifs = [7.25, 71.28, 7.93, 53.1, 8.05, 512.33]
    mini, maxi = min(tarifs), max(tarifs)
    norm = [(t - mini) / (maxi - mini) for t in tarifs]
    print([round(x, 2) for x in norm])
    moy, ecart = reglages_zscore(tarifs)
    z = appliquer_zscore(tarifs, moy, ecart)
    print('Mêmes tarifs en score z :', [round(x, 2) for x in z])


def demo_zscore_ages():
    """b025 : la standardisation (score z) sur les huit âges."""
    ages = [22, 38, 26, 35, 54, 2, 27, 14]
    moy = statistics.mean(ages)
    ecart = statistics.pstdev(ages)
    print(moy, round(ecart, 2))
    z = [round((a - moy) / ecart, 2) for a in ages]
    print(z)


def layer_norm(rangee, gamma=1.0, beta=0.0, eps=1e-5):
    """LayerNorm : normalise UNE rangée (un exemple) sur ses propres valeurs.

    Dans un vrai réseau, gamma et beta sont appris ; ici, on les fixe.
    """
    m = sum(rangee) / len(rangee)
    v = sum((x - m) ** 2 for x in rangee) / len(rangee)
    return [gamma * (x - m) / math.sqrt(v + eps) + beta for x in rangee]


def demo_layernorm():
    """b027 : ne pas confondre notre standardisation avec LayerNorm."""
    for rangee in ([2.0, 4.0, 6.0], [100.0, 300.0, 500.0]):
        print(rangee, '→', [round(x, 2) for x in layer_norm(rangee)])
    print('LayerNorm : chaque exemple seul, recalculé à chaque passage.')
    print('Standardisation : colonne par colonne, une seule fois, avec des réglages figés.')


def lancer():
    titre('ÉTAPE 5 - Mettre à l\u2019échelle (b022 à b027)')
    sous_titre('b022 · L\u2019orchestre et la trompette')
    print('Le tarif (jusqu\u2019à 512) couvre l\u2019âge (jusqu\u2019à 80) : il faut ramener tout le monde au même volume.')
    sous_titre('b023 · Normalisation min-max des âges')
    demo_minmax_ages()
    sous_titre('b024 · Min-max et billet de luxe')
    demo_minmax_tarifs()
    sous_titre('b025 · Standardisation (score z)')
    demo_zscore_ages()
    sous_titre('b026 · La règle pratique')
    print('- Min-max : quand les bornes ont un sens naturel (pixels de 0 à 255).')
    print('- Score z : choix par défaut pour la descente de gradient.')
    print('- Les colonnes 0/1 du one-hot restent telles quelles.')
    sous_titre('b027 · Au passage : LayerNorm')
    demo_layernorm()
