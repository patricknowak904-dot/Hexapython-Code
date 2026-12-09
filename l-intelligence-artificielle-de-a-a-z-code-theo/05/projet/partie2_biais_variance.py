"""Partie 2 - Le compromis biais-variance (blocs b014 à b017)."""
import random

from modeles import fabrique_constante, fabrique_droite, fabrique_lagrange


def demo_archers():
    """b016 : quatre flèches par modèle, une moyenne et une dispersion."""
    vrai = 10
    rigide = [6.0, 6.2, 5.8, 6.0]
    par_coeur = [13.0, 7.0, 12.0, 8.0]

    def mesurer(preds):
        m = sum(preds) / len(preds)
        biais = m - vrai
        var = sum((p - m) ** 2 for p in preds) / len(preds)
        return biais, var

    modeles = {"rigide": rigide, "par cœur": par_coeur}
    for nom, preds in modeles.items():
        b, v = mesurer(preds)
        print(f"{nom:9} biais {b:+.1f}  variance {v:.2f}")


def simulation_biais_variance(nb_tirages=2000, graine=42):
    """Bonus : on rejoue l'expérience de la cible pour de vrai.

    On tire beaucoup d'échantillons bruités de la règle 2x + 1, on entraîne
    chaque modèle sur chacun, et on regarde ses prédictions en un point fixe.
    L'erreur moyenne se décompose exactement en biais² + variance.
    """
    rng = random.Random(graine)  # graine fixée : résultats reproductibles
    xs = [0, 1, 2, 3, 4]
    x0 = 0.5
    vrai = 2 * x0 + 1
    fabriques = {"degré 0": fabrique_constante,
                 "degré 1": fabrique_droite,
                 "degré 4": fabrique_lagrange}
    preds = {nom: [] for nom in fabriques}
    for _ in range(nb_tirages):
        ys = [2 * x + 1 + rng.gauss(0, 1) for x in xs]
        for nom, fabrique in fabriques.items():
            preds[nom].append(fabrique(xs, ys)(x0))

    print(f"Prédictions en x = {x0} (vraie valeur {vrai}),"
          f" sur {nb_tirages} échantillons bruités :")
    for nom, p in preds.items():
        m = sum(p) / len(p)
        biais = m - vrai
        var = sum((v - m) ** 2 for v in p) / len(p)
        erreur = sum((v - vrai) ** 2 for v in p) / len(p)
        print(f"{nom} | biais² {biais ** 2:6.3f} | variance {var:6.3f}"
              f" | erreur {erreur:6.3f}")
    print("Degré 0 : biais énorme. Degré 4 : variance énorme. Degré 1 : le creux.")
