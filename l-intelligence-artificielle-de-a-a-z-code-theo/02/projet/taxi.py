"""Partie 3 : un vrai problème, le prix d'une course de taxi (b016 à b019)."""

from outils import titre, sous_titre

KM = [1, 2, 3, 4]
PRIX = [3, 5, 7, 9]
N = len(KM)


def mse(w, b):
    """Erreur quadratique moyenne de la droite prix = w * km + b."""
    return sum((w * x + b - y) ** 2 for x, y in zip(KM, PRIX)) / N


def gradient(w, b):
    """Les deux pentes de la MSE : chaque course tire sur les boutons."""
    dw = db = 0
    for x, y in zip(KM, PRIX):
        erreur = w * x + b - y
        dw += 2 * erreur * x / N
        db += 2 * erreur / N
    return dw, db


def descente_batch(pas=0.05, iterations=1000, suivi=(1, 2, 1000)):
    """Descente de gradient batch : chaque pas lit toutes les courses."""
    w, b = 0, 0
    print(0, f"{w:.2f}", f"{b:.2f}", f"{mse(w, b):.2f}")
    for i in range(1, iterations + 1):
        dw, db = gradient(w, b)
        w = w - pas * dw
        b = b - pas * db
        if i in suivi:
            c = mse(w, b)
            print(i, f"{w:.2f}", f"{b:.2f}", f"{c:.2f}")
    return w, b


def pas_avant_explosion(pas, seuil=1e9, maximum=500):
    """Nombre de pas avant que le coût dépasse le seuil (None si jamais)."""
    w, b = 0.0, 0.0
    for i in range(1, maximum + 1):
        dw, db = gradient(w, b)
        w, b = w - pas * dw, b - pas * db
        if mse(w, b) > seuil:
            return i
    return None


def moindres_carres():
    """La formule directe de l'épisode 1, qui n'existe que pour les cas simples."""
    mx = sum(KM) / N
    my = sum(PRIX) / N
    cov = sum((x - mx) * (y - my) for x, y in zip(KM, PRIX))
    var = sum((x - mx) ** 2 for x in KM)
    w = cov / var
    return w, my - w * mx


def demo():
    titre("PARTIE 3 - Le taxi : la descente batch sur de vraies données")

    sous_titre("b016 - Coût et gradient au départ (w = b = 0)")
    print(mse(0, 0))
    print(gradient(0, 0))
    print("Deux pentes négatives : il faut augmenter w et b.")

    sous_titre("b017 - Mille pas de descente batch (pas = 0.05)")
    w, b = descente_batch()
    print(f"-> {b:.2f} € de prise en charge et {w:.2f} € par kilomètre")

    sous_titre("b018 - La formule directe, et un pas trop grand")
    wf, bf = moindres_carres()
    print(f"moindres carrés : w = {wf:.2f}, b = {bf:.2f} (même réponse)")
    i = pas_avant_explosion(0.2)
    if i is None:
        print("pas = 0.2 : pas d'explosion observée")
    else:
        print(f"pas = 0.2 : le coût dépasse le milliard au pas n°{i}")

    sous_titre("b019 - Une question d'échelle")
    tonnes = 175e9 * 0.025 / 1e6  # 25 mg par grain de riz, converti en tonnes
    print(f"175 milliards de boutons en grains de riz : environ {tonnes:.0f} tonnes")
    print("Et pourtant, la même règle : un gradient, un petit pas, on recommence.")
