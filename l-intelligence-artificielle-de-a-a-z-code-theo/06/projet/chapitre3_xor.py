"""Chapitre 3 : séparabilité linéaire et problème du XOR (blocs b024 à b037)."""
import math

from neurone import compter_droites, separe, sous_titre
from portes import table_dict


def compter_les_droites():
    """b025 : l'essayeur méthodique teste 729 droites candidates."""
    ET = {(0, 0): 0, (0, 1): 0, (1, 0): 0, (1, 1): 1}
    OU = {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 1}
    crans = [k / 2 for k in range(-4, 5)]
    for nom, table in (("ET", ET), ("OU", OU)):
        n = sum(separe(table, w1, w2, b)
                for w1 in crans for w2 in crans for b in crans)
        print(nom, ":", n, "droites sur", len(crans)**3)


def reponse_pour_le_xor():
    """La question qui fâche : combien de droites séparent le XOR ?"""
    XOR = {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}
    crans = [k / 2 for k in range(-4, 5)]
    print("XOR :", compter_droites(XOR, crans), "droites sur", len(crans)**3)


def table_du_xor():
    """b027 : la cage d'escalier, le va-et-vient, le ou exclusif."""
    def xor(a, b):
        return 1 if a != b else 0

    for a in (0, 1):
        for b in (0, 1):
            print(a, b, "->", xor(a, b))


def perceptron_sur_xor():
    """b028 : le même perceptron, nourri avec la table du XOR."""
    donnees = [((0, 0), 0), ((0, 1), 1),
               ((1, 0), 1), ((1, 1), 0)]
    w = [0, 0]
    b = 0

    def predire(x):
        s = w[0] * x[0] + w[1] * x[1] + b
        return 1 if s > 0 else 0

    for epoque in range(1, 7):
        erreurs = 0
        for x, y in donnees:
            e = y - predire(x)
            if e != 0:
                erreurs += 1
                w[0] += e * x[0]
                w[1] += e * x[1]
                b += e
        print("époque", epoque, "erreurs :", erreurs)

    print("poids", w, "biais", b)
    print([predire(x) for x, _ in donnees])


def preuve_algebrique():
    """b029 : quatre exigences qui ne tiennent jamais ensemble."""
    print("Exigences pour imiter le XOR (sortie 1 si somme > 0) :")
    print("  (0,0) -> 0 :  b <= 0")
    print("  (0,1) -> 1 :  w2 + b > 0")
    print("  (1,0) -> 1 :  w1 + b > 0")
    print("  (1,1) -> 0 :  w1 + w2 + b <= 0")
    print("Additionnons les deux du milieu : (w1 + b) + (w2 + b) > 0")
    print("Or (w1 + b) + (w2 + b) = (w1 + w2 + b) + b, somme de deux termes <= 0")
    print("=> contradiction : aucun réglage (w1, w2, b) ne convient.")
    # Vérification numérique sur une grille plus fine que celle de b025.
    xor = table_dict([0, 1, 1, 0])
    crans = [k / 4 for k in range(-8, 9)]
    n = compter_droites(xor, crans)
    print(f"Vérification sur {len(crans) ** 3} réglages : {n} solution(s).")


def logistique_sur_xor():
    """b033 : une sigmoïde bien douce ne fait pas mieux."""
    donnees = [((0, 0), 0), ((0, 1), 1),
               ((1, 0), 1), ((1, 1), 0)]
    w1 = w2 = b = 0.0

    def proba(x1, x2):
        s = w1 * x1 + w2 * x2 + b
        return 1 / (1 + math.exp(-s))

    for _pas in range(1000):
        g1 = g2 = gb = 0.0
        for (x1, x2), y in donnees:
            ecart = proba(x1, x2) - y
            g1 += ecart * x1
            g2 += ecart * x2
            gb += ecart
        w1 -= 0.5 * g1
        w2 -= 0.5 * g2
        b -= 0.5 * gb

    for (x1, x2), y in donnees:
        p = proba(x1, x2)
        print((x1, x2), "attendu", y, "proba", round(p, 2))


def troisieme_entree():
    """b034 : on triche en ajoutant le produit x1*x2 (une porte ET !)."""
    donnees = [((0, 0), 0), ((0, 1), 1),
               ((1, 0), 1), ((1, 1), 0)]
    w = [0, 0, 0]
    b = 0

    def entrees(x):
        return [x[0], x[1], x[0] * x[1]]

    def predire(x):
        e = entrees(x)
        s = sum(wi * ei for wi, ei in zip(w, e)) + b
        return 1 if s > 0 else 0

    historique = []
    for _epoque in range(20):
        erreurs = 0
        for x, y in donnees:
            d = y - predire(x)
            if d != 0:
                erreurs += 1
                e = entrees(x)
                for i in range(3):
                    w[i] += d * e[i]
                b += d
        historique.append(erreurs)
        if erreurs == 0:
            break

    print("erreurs par époque :", historique)
    print("poids", w, "biais", b)
    print([predire(x) for x, _ in donnees])


def explosion_des_combinaisons():
    """b036 : le commis humain ne passe pas à l'échelle."""
    def paires(n):
        return n * (n - 1) // 2

    def triplets(n):
        return n * (n - 1) * (n - 2) // 6

    for n in [2, 10, 100, 784]:
        print(n, "entrées :", paires(n), "paires,",
              triplets(n), "triplets")


def tour_de_manege():
    """b037 : sur le XOR, les poids repassent par les mêmes valeurs."""
    def marche(z):
        return 1 if z > 0 else 0

    donnees = [((0, 0), 0), ((0, 1), 1),
               ((1, 0), 1), ((1, 1), 0)]
    w1, w2, b = 0, 0, 0
    vus = {}
    for epoque in range(1, 101):
        for (x1, x2), y in donnees:
            erreur = y - marche(w1 * x1 + w2 * x2 + b)
            w1 += erreur * x1
            w2 += erreur * x2
            b += erreur
        etat = (w1, w2, b)
        print("époque", epoque, ":", etat)
        if etat in vus:
            print("déjà vu à l'époque", vus[etat])
            break
        vus[etat] = epoque


def executer():
    """Lance tous les blocs du chapitre 3."""
    sous_titre("b025 - Combien de droites séparent le ET et le OU ?")
    compter_les_droites()
    sous_titre("b025 (suite) - Et pour le XOR ? Voici la réponse")
    reponse_pour_le_xor()
    sous_titre("b027 - La table du XOR (la cage d'escalier)")
    table_du_xor()
    sous_titre("b028 - Le perceptron face au XOR")
    perceptron_sur_xor()
    sous_titre("b029 - La preuve en quatre lignes d'algèbre")
    preuve_algebrique()
    sous_titre("b033 - Une régression logistique sur le XOR")
    logistique_sur_xor()
    sous_titre("b034 - Une troisième entrée : le produit x1*x2")
    troisieme_entree()
    sous_titre("b036 - Combien de combinaisons faudrait-il préparer ?")
    explosion_des_combinaisons()
    sous_titre("b037 - Le perceptron tourne en rond sur le XOR")
    tour_de_manege()
