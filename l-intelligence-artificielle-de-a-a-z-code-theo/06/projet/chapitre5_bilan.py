"""Chapitre 5 : banc d'essai, défi et bilan (blocs b044 à b051)."""
from itertools import product

from neurone import (compter_fonctions_lineaires, diagnostiquer_separabilite,
                     entrainer_perceptron, marche, sous_titre)
from portes import ENTREES, charger_portes, table_liste


def banc_d_essai():
    """b044 : quatre portes, un seul perceptron, vingt époques au maximum."""
    def entrainer(table, epoques=20):
        w1, w2, b = 0, 0, 0
        for _ in range(epoques):
            erreurs = 0
            for x1, x2, cible in table:
                s = w1 * x1 + w2 * x2 + b
                sortie = 1 if s > 0 else 0
                e = cible - sortie
                if e != 0:
                    erreurs += 1
                    w1 += e * x1
                    w2 += e * x2
                    b += e
            if erreurs == 0:
                return w1, w2, b, "appris"
        return w1, w2, b, "échec"

    # Les tables viennent de donnees/portes.csv (ET, OU, NON-ET, XOR).
    portes = charger_portes()
    entrees = ENTREES
    for nom, cibles in portes.items():
        table = [e + (t,) for e, t in zip(entrees, cibles)]
        w1, w2, b, etat = entrainer(table)
        print(f"{nom:7} {etat:7} w=({w1}, {w2}) b={b}")


def xor_en_briques_non_et():
    """b045 : le XOR se fabrique avec quatre neurones NON-ET bien branchés."""
    appris = entrainer_perceptron(table_liste(charger_portes()["NON-ET"]))
    (w1, w2), b = appris["poids"], appris["biais"]
    print(f"Brique NON-ET apprise : w=({w1}, {w2}) b={b}")

    def non_et(a, c):
        return marche(w1 * a + w2 * c + b)

    def xor_en_briques(a, c):
        n1 = non_et(a, c)
        n2 = non_et(a, n1)
        n3 = non_et(c, n1)
        return non_et(n2, n3)

    for a, c in ENTREES:
        print(a, c, "->", xor_en_briques(a, c))
    print("La limite ne vient pas du neurone, elle vient de sa solitude.")


def entrainer_trois_poids(table, epoques=20):
    """b047 : la fonction entrainer adaptée à trois entrées."""
    w = [0, 0, 0]
    b = 0
    for n in range(1, epoques + 1):
        erreurs = 0
        for x, cible in table:
            s = sum(wi * xi for wi, xi in zip(w, x)) + b
            e = cible - (1 if s > 0 else 0)
            if e:
                erreurs += 1
                w = [wi + e * xi for wi, xi in zip(w, x)]
                b += e
        if erreurs == 0:
            return f"appris en {n} époques, w={w} b={b}"
    return f"échec après {epoques} époques"


def tables_du_defi():
    """Les deux tables du défi : majorité et parité à trois entrées."""
    entrees = list(product([0, 1], repeat=3))
    majorite = [(x, int(sum(x) >= 2)) for x in entrees]
    parite = [(x, sum(x) % 2) for x in entrees]
    return majorite, parite


def correction_du_defi():
    """b046-b047 : la majorité s'apprend, la parité fait tourner en rond."""
    print("Défi : la majorité (vote à trois) et la parité (nombre de 1 impair).")
    majorite, parite = tables_du_defi()
    print("Majorité :", entrainer_trois_poids(majorite))
    print("Parité   :", entrainer_trois_poids(parite))


def degringolade():
    """b048 : combien de fonctions logiques un neurone seul sait-il calculer ?"""
    connus = {2: 14, 3: 104, 4: 1882}
    for n in (2, 3, 4):
        # Des poids entiers jusqu'à n suffisent largement pour n <= 4.
        apprenables, total = compter_fonctions_lineaires(n, poids_max=n)
        part = 100 * apprenables / total
        print(f"{n} entrées : {apprenables} apprenables sur {total} "
              f"({part:.1f} %) - valeur connue : {connus[n]}")


def test_de_separabilite():
    """b049 : le vrai signe, c'est la boucle."""
    portes = charger_portes()
    majorite, parite = tables_du_defi()
    cas = {nom: table_liste(cibles) for nom, cibles in portes.items()}
    cas["Majorité"] = majorite
    cas["Parité"] = parite
    for nom, donnees in cas.items():
        d = diagnostiquer_separabilite(donnees)
        if d["verdict"] == "séparable":
            print(f"{nom:9} séparable     : zéro erreur à l'époque {d['epoque']}")
        elif d["verdict"] == "non séparable":
            print(f"{nom:9} non séparable : l'état de l'époque {d['epoque']} "
                  f"est celui de l'époque {d['deja_vu']} (boucle)")
        else:
            print(f"{nom:9} indéterminé après {d['epoque']} époques")


def recapitulatif():
    """b051 : ce que ce petit neurone nous a appris."""
    points = [
        "somme pondérée + biais, puis fonction d'activation",
        "poids = importance de chaque entrée, biais = hauteur de la barre",
        "activations : seuil (marche), sigmoïde (S), ReLU (rampe)",
        "règle de Rosenblatt : on ne corrige que les erreurs ; elle converge",
        "  dès que les données sont linéairement séparables (Novikoff)",
        "marche remplacée par une sigmoïde = régression logistique",
        "une seule frontière droite : XOR et parité restent hors d'atteinte",
    ]
    for point in points:
        print("-", point)
    print("Un neurone seul est une brique, pas un bâtiment.")


def executer():
    """Lance tous les blocs du chapitre 5."""
    sous_titre("b044 - Banc d'essai des quatre portes")
    banc_d_essai()
    sous_titre("b045 - Le XOR construit avec des briques NON-ET")
    xor_en_briques_non_et()
    sous_titre("b047 - Correction du défi : majorité et parité")
    correction_du_defi()
    sous_titre("b048 - La dégringolade des fonctions apprenables")
    degringolade()
    sous_titre("b049 - Le test de séparabilité offert par le perceptron")
    test_de_separabilite()
    sous_titre("b051 - Récapitulatif")
    recapitulatif()
