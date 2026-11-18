"""Partie 5 : le taux d'apprentissage et la courbe du coût (b021 à b029, b043)."""

import graphiques
import taxi
from outils import titre, sous_titre


# --- La cuvette dont le fond est en w = 3 -----------------------------------

def cout(w):
    return (w - 3) ** 2


def gradient(w):
    return 2 * (w - 3)


def dix_pas(pas, depart=0.0):
    """Position après dix pas de descente."""
    w = depart
    for _ in range(10):
        w = w - pas * gradient(w)
    return w


def nb_pas(pas):
    """Nombre de pas pour que le coût passe sous 0.01."""
    w = 0.0
    for i in range(1, 1001):
        w = w - pas * 2 * (w - 3)
        if (w - 3) ** 2 < 0.01:
            return i
        if (w - 3) ** 2 > 1e6:
            return "diverge"
    return "trop lent"


def historique_couts(pas, iterations, depart=0.0):
    """Le thermomètre : le coût noté avant chaque pas."""
    w = depart
    couts = []
    for _ in range(iterations):
        couts.append(cout(w))
        w = w - pas * gradient(w)
    return couts


# --- Le petit outil de diagnostic (b043), sur la cuvette x² ----------------

def courbe(pas, x=2.0, n=4):
    couts = []
    for _ in range(n):
        couts.append(x * x)
        x = x - pas * 2 * x
    return couts


def diagnostic(couts):
    if couts[-1] > couts[0]:
        return "ça diverge : pas divisé par 10"
    baisse = (couts[0] - couts[-1]) / couts[0]
    if baisse < 0.5:
        return "trop lent : pas multiplié par 3"
    return "bon réglage : on garde"


# --- La recette du praticien (b029), appliquée au taxi ---------------------

def couts_taxi(pas, iterations=30):
    """Courbe du coût du taxi sur quelques dizaines d'itérations."""
    w, b = 0.0, 0.0
    couts = [taxi.mse(w, b)]
    for _ in range(iterations):
        dw, db = taxi.gradient(w, b)
        w, b = w - pas * dw, b - pas * db
        couts.append(taxi.mse(w, b))
    return couts


def etat_courbe(couts):
    """Lecture d'une courbe : explose, plate ou descend."""
    if couts[-1] > couts[0]:
        return "explose"
    if couts[-1] > 0.5 * couts[0]:
        return "plate"
    return "descend"


def recette_du_praticien(depart=0.1):
    """Puissances de dix pour l'ordre de grandeur, puis affinage par 3."""
    pas = depart
    journal = []
    etat = None
    for _ in range(8):
        etat = etat_courbe(couts_taxi(pas))
        journal.append((pas, etat))
        if etat == "explose":
            pas = pas / 10
        elif etat == "plate":
            pas = pas * 10
        else:
            break
    # Affinage : on garde le plus grand pas qui descend encore proprement.
    if etat == "descend":
        while etat_courbe(couts_taxi(pas * 3)) == "descend":
            pas = pas * 3
            journal.append((pas, "descend, affinage"))
    return pas, journal


def demo():
    titre("PARTIE 5 - Le taux d'apprentissage")

    sous_titre("b021 - La règle : w = w - pas * pente")
    print("Le 'pas' qui multiplie la pente s'appelle le taux d'apprentissage.")

    sous_titre("b022 - Trois tailles de pas, dix pas chacune")
    for pas in [0.01, 0.4, 1.1]:
        w = dix_pas(pas)
        print(pas, round(w, 3), round(cout(w), 3))

    sous_titre("b024 - La divergence prise sur le fait (pas = 1.1)")
    w = 0.0
    for i in range(1, 7):
        w = w - 1.1 * 2 * (w - 3)
        print(i, round(w, 2), round(cout(w), 2))
    print("À chaque pas, l'écart au fond est multiplié par", round(1 - 1.1 * 2, 2))

    sous_titre("b026 - Combien de pas pour passer sous 0.01 ?")
    for pas in [0.001, 0.01, 0.1, 0.4, 0.9, 1.1]:
        print(pas, nb_pas(pas))

    sous_titre("b028 - La courbe du coût en dièses (pas = 0.1)")
    for i, c in enumerate(historique_couts(0.1, 8)):
        print(i, "#" * int(c * 4), round(c, 2))

    series = {pas: historique_couts(pas, 15) for pas in [0.01, 0.1, 0.9, 1.1]}
    chemin = graphiques.tracer_courbes_cout(series)
    print(f"graphique enregistré : sorties/{chemin.name}")

    sous_titre("b029 - La recette du praticien, sur le taxi (30 itérations par essai)")
    for depart in (0.1, 1.0, 0.0001):
        pas, journal = recette_du_praticien(depart)
        etapes = " -> ".join(f"{p:g} ({etat})" for p, etat in journal)
        print(f"départ {depart:g} : {etapes}")
        print(f"   pas retenu : {pas:g}")

    sous_titre("b043 - Un petit outil de diagnostic (cuvette x², 4 points)")
    for pas in [1.5, 0.001, 0.1]:
        c = courbe(pas)
        print(pas, "->", diagnostic(c), f"(coût {c[0]:g} -> {c[-1]:.3g})")

    sous_titre("b044 - Lire la courbe comme une baignoire")
    print("baisse franche puis ralentit : tout va bien")
    print("baisse d'un millimètre      : pas trop petit")
    print("le niveau monte             : pas trop grand (ou signe inversé)")
