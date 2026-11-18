"""Partie 6 : batch, stochastique et mini-batch (blocs b030 à b042)."""

import csv
import random
from pathlib import Path

from outils import titre, sous_titre

DOSSIER = Path(__file__).resolve().parent

# Quatre exemples un peu bruités, comme dans la vraie vie (b032, b036)
XS_BRUITES = [1, 2, 3, 4]
YS_BRUITES = [3, 5, 5, 8]

# Quatre exemples parfaitement alignés : le bon poids vaut 2 (b034)
XS_PARFAITS = [1, 2, 3, 4]
YS_PARFAITS = [2, 4, 6, 8]


def gradients_individuels(xs, ys, w):
    """L'avis de chaque exemple sur la direction à prendre (modèle y = w x)."""
    return [2 * (w * x - y) * x for x, y in zip(xs, ys)]


def entraine_1d(xs, ys, taille, epoques=10, lr=0.01):
    """Une seule fonction pour les trois méthodes : seule la taille du lot change."""
    w, pas = 0.0, 0
    for _ in range(epoques):
        for i in range(0, len(xs), taille):
            lx = xs[i:i + taille]
            ly = ys[i:i + taille]
            g = sum(2 * (w * x - y) * x for x, y in zip(lx, ly)) / len(lx)
            w -= lr * g
            pas += 1
    return w, pas


def charger_velos():
    """Lit les huit trajets de la location de vélos (donnees/velos.csv)."""
    chemin = DOSSIER / "donnees" / "velos.csv"
    heures, prix = [], []
    with open(chemin, newline="", encoding="utf-8") as fichier:
        for ligne in csv.DictReader(fichier):
            heures.append(float(ligne["heures"]))
            prix.append(float(ligne["prix"]))
    return heures, prix


def entraine_mini_batch(xs, ys, taille=2, pas=0.01, epoques=5000,
                        melanger=False, graine=42):
    """Mini-batch sur le modèle prix = w * x + b.

    Le manège d'une époque : (mélanger), découper en lots,
    gradient moyen du lot, un pas, et on recommence.
    """
    w, b = 0.0, 0.0
    mises_a_jour = 0
    indices = list(range(len(xs)))
    rng = random.Random(graine)  # graine fixée : résultats reproductibles
    for _ in range(epoques):
        if melanger:
            rng.shuffle(indices)
        for i in range(0, len(indices), taille):
            lot = indices[i:i + taille]
            m = len(lot)
            ec = [w * xs[j] + b - ys[j] for j in lot]
            dw = 2 / m * sum(e * xs[j] for e, j in zip(ec, lot))
            db = 2 / m * sum(ec)
            w -= pas * dw
            b -= pas * db
            mises_a_jour += 1
    return w, b, mises_a_jour


def tableau_lecture(n_exemples=1_000_000):
    """Combien d'exemples lus par pas, et combien de pas par époque."""
    reglages = [("batch", n_exemples), ("mini-batch 64", 64),
                ("mini-batch 256", 256), ("SGD", 1)]
    for nom, taille in reglages:
        pas_par_epoque = -(-n_exemples // taille)  # division arrondie au-dessus
        print(f"{nom:<15} : {taille:>9} exemples par pas | "
              f"{pas_par_epoque:>9} pas par époque")


def demo():
    titre("PARTIE 6 - Batch, stochastique et mini-batch")

    sous_titre("b031 - Un million d'exemples : combien coûte un pas ?")
    tableau_lecture()

    sous_titre("b032 - Chaque exemple a son avis (w = 2, le fond)")
    grads = gradients_individuels(XS_BRUITES, YS_BRUITES, 2.0)
    for x, g in zip(XS_BRUITES, grads):
        print(f"exemple x={x} : gradient {g:+.1f}")
    print(f"moyenne du lot : {sum(grads) / len(grads):+.1f}")

    sous_titre("b034 - Banc d'essai : même travail, 40 exemples lus chacun")
    reglages = [("batch", 4), ("mini-batch", 2), ("SGD", 1)]
    for nom, t in reglages:
        w, pas = entraine_1d(XS_PARFAITS, YS_PARFAITS, t)
        print(f"{nom:<10} : w = {w:.3f} en {pas} pas")

    sous_titre("b036 - Le SGD fait trembler la bille déjà au fond")
    w = 2.0
    lr = 0.01
    for x, y in zip(XS_BRUITES, YS_BRUITES):
        g = 2 * (w * x - y) * x
        w -= lr * g
        print(f"après x={x} : w = {w:.3f}")

    sous_titre("b040 - Location de vélos : mini-lots de 2, 5000 époques")
    heures, prix = charger_velos()
    w, b, n = entraine_mini_batch(heures, prix)
    print("mises à jour :", n)
    print("w =", round(w, 2), "| b =", round(b, 2))

    sous_titre("b041 - Comme dans un vrai projet : on mélange à chaque époque")
    w, b, n = entraine_mini_batch(heures, prix, melanger=True, graine=42)
    print("mises à jour :", n)
    print("w =", round(w, 2), "| b =", round(b, 2), "(graine 42)")

    sous_titre("b042 - À retenir")
    print("Dans les bibliothèques, 'SGD' désigne presque toujours du mini-batch.")
