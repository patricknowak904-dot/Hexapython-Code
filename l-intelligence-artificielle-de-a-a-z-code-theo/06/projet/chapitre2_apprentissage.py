"""Chapitre 2 : la règle de Rosenblatt en action (blocs b014 à b023).

Règle du perceptron :
    erreur = cible - prediction
    w[i] += erreur * x[i]
    b    += erreur
"""
import math

from neurone import sous_titre


def une_correction():
    """b015 : une seule correction, pas à pas."""
    w = [0, 0]
    b = 0
    x = [0, 1]
    cible = 0

    def predire(w, b, x):
        z = w[0] * x[0] + w[1] * x[1] + b
        return 1 if z >= 0 else 0

    pred = predire(w, b, x)
    erreur = cible - pred
    print("avant :", pred, "erreur :", erreur)
    w = [w[0] + erreur * x[0], w[1] + erreur * x[1]]
    b = b + erreur
    print("poids :", w, "biais :", b)
    print("après :", predire(w, b, x))


def apprendre_et_epoque_par_epoque():
    """b016 : la porte ET, époque après époque (seuil >= 0)."""
    donnees = [((0, 0), 0), ((0, 1), 0),
               ((1, 0), 0), ((1, 1), 1)]
    w = [0, 0]
    b = 0

    def predire(x):
        # predire lit w et b dans la fonction englobante, à jour à chaque appel.
        z = w[0] * x[0] + w[1] * x[1] + b
        return 1 if z >= 0 else 0

    for epoque in range(1, 11):
        fautes = 0
        for x, cible in donnees:
            erreur = cible - predire(x)
            if erreur != 0:
                fautes += 1
                w[0] += erreur * x[0]
                w[1] += erreur * x[1]
                b += erreur
        print("époque", epoque, "fautes :", fautes,
              "w =", w, "b =", b)
        if fautes == 0:
            break


def apprendre_ou():
    """b018 : même code, même règle, seule la table change."""
    def predire(x, w, b):
        s = w[0] * x[0] + w[1] * x[1] + b
        return 1 if s > 0 else 0

    donnees = [((0, 0), 0), ((0, 1), 1),
               ((1, 0), 1), ((1, 1), 1)]
    w, b, lr = [0, 0], 0, 1
    for epoque in range(10):
        erreurs = 0
        for x, y in donnees:
            e = y - predire(x, w, b)
            if e != 0:
                erreurs += 1
                w[0] += lr * e * x[0]
                w[1] += lr * e * x[1]
                b += lr * e
        if erreurs == 0:
            break
    print("époques :", epoque + 1)
    print("poids :", w, "biais :", b)
    for x, y in donnees:
        print(x, "->", predire(x, w, b))


def portes_reglees_a_la_main():
    """b019 : les poids disent ce qui compte, le biais dit la difficulté."""
    def neurone(x1, x2, w1, w2, b):
        return 1 if w1 * x1 + w2 * x2 + b > 0 else 0

    portes = {"ET": (1, 1, -1.5),
              "OU": (1, 1, -0.5),
              "NON-ET": (-1, -1, 1.5)}
    for nom, (w1, w2, b) in portes.items():
        sorties = [neurone(a, c, w1, w2, b)
                   for a in (0, 1) for c in (0, 1)]
        print(nom.ljust(6), sorties)


def porte_de_grange():
    """b020 : le ressort (biais) et la force des épaules (poids)."""
    for nom, ressort in (("ressort raide (ET)", -1.5), ("ressort souple (OU)", -0.5)):
        ouvertures = [int(1 * x1 + 1 * x2 + ressort > 0)
                      for x1 in (0, 1) for x2 in (0, 1)]
        print(f"{nom:20} -> porte ouverte : {ouvertures}")


def perceptron_contre_logistique():
    """b022 : même somme, même biais, seule l'activation change."""
    def seuil(s):
        return 1 if s > 0 else 0

    def sigmoide(s):
        return 1 / (1 + math.exp(-s))

    y = 1  # la bonne réponse
    for s in (-0.3, 0.3, 3.0):
        e_perc = y - seuil(s)
        e_logi = y - sigmoide(s)
        print(s, "| perceptron :", e_perc,
              "| logistique :", round(e_logi, 3))
    print("Dans les deux cas : poids += pas * correction * entrée.")


def la_famille_du_neurone():
    """b023 : changez seulement l'activation, et le neurone change de nom."""
    print("entrées x poids + biais -> seuil    = perceptron")
    print("entrées x poids + biais -> sigmoïde = régression logistique")
    print("entrées x poids + biais -> ReLU     = neurone ReLU")
    print("Limite commune : la frontière reste une droite.")


def executer():
    """Lance tous les blocs du chapitre 2."""
    sous_titre("b015 - Une seule correction, pas à pas")
    une_correction()
    sous_titre("b016 - Le perceptron apprend le ET, époque par époque")
    apprendre_et_epoque_par_epoque()
    sous_titre("b018 - Le perceptron apprend le OU")
    apprendre_ou()
    sous_titre("b019 - ET, OU, NON-ET réglés à la main")
    portes_reglees_a_la_main()
    sous_titre("b020 - La porte de grange et son ressort")
    porte_de_grange()
    sous_titre("b022 - Perceptron contre régression logistique")
    perceptron_contre_logistique()
    sous_titre("b023 - Une seule famille, plusieurs activations")
    la_famille_du_neurone()
