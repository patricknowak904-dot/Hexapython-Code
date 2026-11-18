"""Partie 7 : les pièges classiques (blocs b045 à b047)."""

import taux as module_taux
from outils import titre, sous_titre

# Le livreur : durée (minutes) selon la distance et le nombre d'étages
DUREE = [11, 23, 32]
ETAGES = [1, 3, 2]
METRES = [1000, 2000, 3000]
KM = [m / 1000 for m in METRES]


def gradient_au_depart(xs, ys):
    """Gradient d'un poids quand tous les poids valent zéro."""
    s = sum(-y * x for x, y in zip(xs, ys))
    return round(2 / len(ys) * s)


def descente_livreur(distances, pas, iterations=500):
    """Descente batch sur durée = w_d * distance + w_e * étages.

    Renvoie (w_d, w_e, [coût de départ, coût final]) ou None si ça diverge.
    """
    n = len(DUREE)

    def cout(w_d, w_e):
        total = 0.0
        for d, e, y in zip(distances, ETAGES, DUREE):
            err = w_d * d + w_e * e - y
            total += err * err
        return total / n

    w_d, w_e = 0.0, 0.0
    cout_depart = cout(w_d, w_e)
    for _ in range(iterations):
        g_d = g_e = 0.0
        for d, e, y in zip(distances, ETAGES, DUREE):
            err = w_d * d + w_e * e - y
            g_d += 2 * err * d / n
            g_e += 2 * err * e / n
        w_d -= pas * g_d
        w_e -= pas * g_e
        if abs(w_d) > 1e12 or abs(w_e) > 1e12:
            return None
    return w_d, w_e, [cout_depart, cout(w_d, w_e)]


def montee_par_erreur(x=2.0, pas=0.1, etapes=3):
    """Le bug le plus bête : un + au lieu d'un - (coût = x²)."""
    couts = [x * x]
    for _ in range(etapes):
        pente = 2 * x
        x = x + pas * pente  # oups : + au lieu de -
        couts.append(x * x)
    return couts


def ordre_de_verification(couts, pas, poids_immobile=False):
    """La grille du mécanicien, du piège le plus bête au plus subtil."""
    if couts[-1] > couts[0] and pas <= 0.1:
        return "le coût monte avec un petit pas : vérifiez le SIGNE"
    if couts[-1] > couts[0]:
        return "le coût monte avec un grand pas : divisez le pas par 10"
    if poids_immobile:
        return "un poids ne bouge pas : vérifiez l'ÉCHELLE des variables"
    if couts[-1] > 0.5 * couts[0]:
        return "descente à pas de tortue : multipliez le pas par 3"
    return "tout va bien : on garde le réglage"


def demo():
    titre("PARTIE 7 - Les pièges classiques")

    sous_titre("b045 - Le livreur : des unités qui déforment le paysage")
    print("en mètres :", gradient_au_depart(METRES, DUREE))
    print("en km     :", gradient_au_depart(KM, DUREE))
    print("étages    :", gradient_au_depart(ETAGES, DUREE))
    print()
    resultat_metres = None
    essais = [("mètres", METRES, 1e-7), ("mètres", METRES, 0.05), ("km", KM, 0.05)]
    for unite, distances, pas in essais:
        res = descente_livreur(distances, pas)
        if res is None:
            print(f"{unite:<6} pas={pas:g} : diverge, le poids de la distance s'envole")
            continue
        w_d, w_e, c = res
        if unite == "mètres":
            resultat_metres = res
        print(f"{unite:<6} pas={pas:g} : poids distance={w_d:.5f} "
              f"poids étages={w_e:.5f} | coût {c[0]:.0f} -> {c[1]:.4f}")
    print("Règle exacte de ces données : 10 min par km (0.01 par mètre) + 1 min par étage.")

    sous_titre("b046 - Un + au lieu d'un - : la montée de gradient")
    couts = montee_par_erreur()
    for etape, c in enumerate(couts[1:]):
        print(etape, round(c, 2))

    sous_titre("b047 - L'ordre de vérification du mécanicien")
    cas = [
        ("signe inversé, pas 0.1", couts, 0.1, False),
        ("cuvette x², pas 1.5", module_taux.courbe(1.5), 1.5, False),
        ("cuvette x², pas 0.001", module_taux.courbe(0.001), 0.001, False),
        ("cuvette x², pas 0.1", module_taux.courbe(0.1), 0.1, False),
    ]
    if resultat_metres is not None:
        _, w_e, c = resultat_metres
        cas.insert(2, ("livreur en mètres", c, 1e-7, abs(w_e) < 0.01))
    for nom, c, pas, immobile in cas:
        print(f"{nom:<24} -> {ordre_de_verification(c, pas, immobile)}")
