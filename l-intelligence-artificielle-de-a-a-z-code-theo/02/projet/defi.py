"""Partie 9 : le défi du glacier, sa solution et son prolongement (b051 à b057)."""

import math

from outils import titre, sous_titre

X = [1, 2, 3, 4, 5, 6]        # heures de soleil
Y = [5, 8, 11, 14, 17, 20]    # cornets vendus (dizaines)


def cout(w, b):
    """MSE. On écrit e * e : une puissance de float qui explose lève une erreur."""
    s = 0.0
    for x, y in zip(X, Y):
        e = w * x + b - y
        s += e * e
    return s / len(X)


def entraine(taux, epoques=3000, taille=2):
    """La solution du défi (b052) : mini-batch par lots de `taille`."""
    w, b = 0.0, 0.0
    for _ in range(epoques):
        for i in range(0, len(X), taille):
            xs, ys = X[i:i + taille], Y[i:i + taille]
            gw = gb = 0.0
            for x, y in zip(xs, ys):
                e = w * x + b - y
                gw += 2 * e * x / len(xs)
                gb += 2 * e / len(xs)
            w, b = w - taux * gw, b - taux * gb
        if abs(w) > 1e6:
            return "diverge", w, b
    if cout(w, b) > 0.01:
        return "trop lent", w, b
    return "ok", w, b


def une_epoque(w, b, taux, taille):
    """Un tour de manège : un pas par lot, dans l'ordre des données."""
    for i in range(0, len(X), taille):
        xs, ys = X[i:i + taille], Y[i:i + taille]
        gw = gb = 0.0
        for x, y in zip(xs, ys):
            e = w * x + b - y
            gw += 2 * e * x / len(xs)
            gb += 2 * e / len(xs)
        w, b = w - taux * gw, b - taux * gb
    return w, b


def s_envole(w):
    """Vrai si le poids est infini, indéfini ou au-delà du million."""
    return not math.isfinite(w) or abs(w) > 1e6


def decroche(taux, taille, epoques=300):
    """La bille décroche-t-elle avec ce taux et cette taille de lot ?"""
    w, b = 0.0, 0.0
    for _ in range(epoques):
        w, b = une_epoque(w, b, taux, taille)
        if s_envole(w):
            return True
    return False


def frontiere(taille, increment=0.005, essais=40):
    """Premier taux (par pas de 0.005) pour lequel la bille décroche."""
    for k in range(1, essais + 1):
        taux = k * increment  # multiplication : pas d'erreurs d'arrondi cumulées
        if decroche(taux, taille):
            return taux
    return None


def epoques_pour_converger(taux, taille=2, seuil=0.01, maximum=3000):
    """Nombre d'époques pour que le coût passe sous le seuil."""
    w, b = 0.0, 0.0
    for epoque in range(1, maximum + 1):
        w, b = une_epoque(w, b, taux, taille)
        if s_envole(w):
            return "diverge"
        if cout(w, b) < seuil:
            return epoque
    return "trop lent"


def demo():
    titre("PARTIE 9 - Le défi du glacier")

    sous_titre("b052 - Solution : mini-batch par lots de 2, 3000 époques")
    for taux in [0.0001, 0.02, 0.1]:
        verdict, w, b = entraine(taux)
        if verdict == "ok":
            print(f"taux {taux} : ok, w={w:.3f} b={b:.3f}")
        else:
            print(f"taux {taux} : {verdict}")
    print("-> 30 cornets de plus par heure de soleil, 20 même par temps gris.")

    sous_titre("b053 - Prolongement : où la bille décroche-t-elle ? (300 époques)")
    reglages = [(6, "batch (lots de 6)"), (2, "mini-batch (lots de 2)"),
                (1, "SGD (lots de 1)")]
    for taille, nom in reglages:
        limite = frontiere(taille)
        if limite is None:
            print(f"{nom:<24} : ne décroche pas jusqu'à 0.200")
        else:
            print(f"{nom:<24} : décroche à partir d'un taux de {limite:.3f}")
    print("La frontière dépend de la taille des lots : on règle les deux ensemble.")

    sous_titre("b057 - Quel taux fait converger le glacier le plus vite ? (lots de 2)")
    rapides = {}
    for taux in [0.001, 0.005, 0.01, 0.02, 0.025, 0.03]:
        r = epoques_pour_converger(taux)
        if isinstance(r, int):
            rapides[taux] = r
            print(f"taux {taux:<6} : {r} époques")
        else:
            print(f"taux {taux:<6} : {r}")
    if rapides:
        meilleur = min(rapides, key=rapides.get)
        print(f"Le plus rapide ici : {meilleur} ({rapides[meilleur]} époques).")
        print("Aviez-vous deviné ? Dites-le en commentaire !")
