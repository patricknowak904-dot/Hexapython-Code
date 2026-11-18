"""Partie 2 et 4 : le gradient et le paysage du coût (b011 à b015, b020, b037)."""

import random

from outils import titre, sous_titre


# --- Le bol à deux boutons (b012, b014) -------------------------------------

def cout_bol(a, b):
    """Un bol trois fois plus raide dans la direction de b."""
    return a**2 + 3 * b**2


def gradient_bol(a, b):
    """Les deux dérivées partielles : on fige un bouton et on remue l'autre."""
    da = 2 * a
    db = 6 * b
    return da, db


def gradient_a_tatons(f, a, b, h=1e-6):
    """Le même gradient, mesuré à tâtons : un pas vers l'est, un pas vers le nord."""
    da = (f(a + h, b) - f(a, b)) / h
    db = (f(a, b + h) - f(a, b)) / h
    return da, db


# --- La rampe de skate (b015) -----------------------------------------------

def gradient_rampe(a, b):
    """Rampe a² + 50 b² : parois très raides (b), fond presque plat (a)."""
    return 2 * a, 100 * b


# --- Un relief à deux creux (b020, b037) ------------------------------------

def relief(x):
    """Un sentier avec un creux secondaire (x > 0) et un vrai fond (x < 0)."""
    return x**4 - 3 * x**2 + x


def pente_relief(x):
    """Dérivée exacte du relief."""
    return 4 * x**3 - 6 * x + 1


def descente_sage(depart, pas=0.01, iterations=3000):
    """Descente classique : elle s'arrête dans le premier creux venu."""
    x = depart
    for _ in range(iterations):
        x = x - pas * pente_relief(x)
    return x


def descente_secouee(depart, pas=0.01, iterations=3000, bruit=10.0, graine=0):
    """Même descente, mais la pente est mesurée avec un bruit qui s'atténue.

    C'est une caricature du SGD : chaque pente est un peu fausse,
    et ces secousses peuvent faire sortir la bille d'un petit creux.
    """
    rng = random.Random(graine)
    x = depart
    for t in range(iterations):
        intensite = bruit * (1 - t / iterations)
        x = x - pas * (pente_relief(x) + rng.gauss(0, intensite))
    return x


def demo_gradient():
    titre("PARTIE 2 - Le gradient : une pente par bouton")

    sous_titre("b012 - Le gradient au point (4, 2)")
    print(cout_bol(4, 2))
    print(gradient_bol(4, 2))
    da, db = gradient_a_tatons(cout_bol, 4, 2)
    print(f"mesuré à tâtons : ({da:.2f}, {db:.2f}) -> on marche à l'opposé")

    sous_titre("b014 - Trois pas sur le bol")
    a, b = 4, 2
    pas = 0.1
    for i in range(1, 4):
        da, db = gradient_bol(a, b)
        a = a - pas * da
        b = b - pas * db
        print(i, f"{a:.3f}", f"{b:.3f}", f"{cout_bol(a, b):.3f}")

    sous_titre("b015 - La rampe de skate : la bille rebondit de paroi en paroi")
    a, b = 10.0, 1.0
    pas = 0.019
    for i in range(1, 7):
        ga, gb = gradient_rampe(a, b)
        a, b = a - pas * ga, b - pas * gb
        print(f"pas {i} : a (le long de la vallée) = {a:6.3f} | "
              f"b (d'une paroi à l'autre) = {b:+.3f}")
    print("b change de signe à chaque pas, alors que a n'avance presque pas.")


def demo_minimums():
    titre("PARTIE 4 - Un relief tourmenté : minimums locaux")

    sous_titre("b020 - Une bille trop sage reste dans le premier creux")
    for depart in (2.0, -2.0):
        x = descente_sage(depart)
        print(f"départ {depart:+.1f} -> arrêt en x = {x:+.3f}, "
              f"altitude {relief(x):+.3f}, pente {pente_relief(x):+.4f}")
    print("Les deux pentes finales sont nulles, mais un des deux fonds est plus bas.")

    sous_titre("b037 - Avec des secousses qui s'atténuent, depuis x = +2")
    evasions = 0
    for graine in range(5):
        x = descente_secouee(2.0, graine=graine)
        lieu = "vrai fond" if x < 0 else "creux secondaire"
        evasions += x < 0
        print(f"graine {graine} : x final = {x:+.3f} ({lieu})")
    print(f"{evasions} bille(s) sur 5 sont sorties du creux secondaire.")
    print("Ce n'est pas une garantie mathématique : c'est un effet fréquent.")
