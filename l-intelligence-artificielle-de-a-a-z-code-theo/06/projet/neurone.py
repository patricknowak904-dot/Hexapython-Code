"""Boîte à outils de l'épisode 6 : le neurone artificiel (perceptron).

On y trouve les pièces du neurone (somme pondérée, biais, activations),
la règle d'apprentissage de Rosenblatt, et des outils pour étudier la
séparabilité linéaire (détection de boucle, comptage des fonctions).
"""
import math
from itertools import product

LARGEUR = 66


# ----------------------------------------------------------------------
# Affichage
# ----------------------------------------------------------------------
def titre_chapitre(texte):
    """Affiche un grand titre de chapitre encadré."""
    print()
    print("=" * LARGEUR)
    print(texte)
    print("=" * LARGEUR)


def sous_titre(texte):
    """Affiche le titre d'un bloc de l'épisode."""
    print()
    print(f"--- {texte} ---")


# ----------------------------------------------------------------------
# Les pièces du neurone
# ----------------------------------------------------------------------
def somme_ponderee(entrees, poids, biais=0):
    """Multiplie chaque entrée par son poids, additionne, puis ajoute le biais."""
    return sum(x * w for x, w in zip(entrees, poids)) + biais


def seuil(z):
    """Fonction seuil de Rosenblatt : 1 dès que z est positif ou nul."""
    return 1 if z >= 0 else 0


def marche(z):
    """Marche stricte : 1 seulement si z est strictement positif."""
    return 1 if z > 0 else 0


def sigmoide(z):
    """Courbe en S de la régression logistique (épisode 3)."""
    return 1 / (1 + math.exp(-z))


def relu(z):
    """Unité linéaire rectifiée : on garde le positif, on coupe le négatif."""
    return max(0, z)


def pente_relu(z):
    """Pente de ReLU : 0 côté négatif, 1 côté positif."""
    return 1 if z > 0 else 0


def pente_numerique(f, z, h=0.001):
    """Pente approchée de f en z (différence centrée)."""
    return round((f(z + h) - f(z - h)) / (2 * h), 3)


def predire(poids, biais, x, activation=marche):
    """Réponse du neurone pour l'entrée x."""
    return activation(somme_ponderee(x, poids, biais))


# ----------------------------------------------------------------------
# La règle d'apprentissage du perceptron
# ----------------------------------------------------------------------
def entrainer_perceptron(donnees, epoques=20, taux=1, activation=marche,
                         avec_biais=True, arret_si_parfait=True):
    """Entraîne un perceptron dont les poids et le biais partent de zéro.

    donnees : liste de couples (entrées, cible).
    Renvoie un dictionnaire : poids, biais, erreurs par époque, appris.
    """
    poids = [0] * len(donnees[0][0])
    biais = 0
    historique = []
    for _ in range(epoques):
        erreurs = 0
        for x, cible in donnees:
            erreur = cible - predire(poids, biais, x, activation)
            if erreur != 0:
                erreurs += 1
                # Seules les entrées allumées font bouger leur poids.
                poids = [w + taux * erreur * xi for w, xi in zip(poids, x)]
                if avec_biais:
                    biais += taux * erreur
        historique.append(erreurs)
        if erreurs == 0 and arret_si_parfait:
            break
    return {"poids": poids, "biais": biais, "erreurs": historique,
            "appris": historique[-1] == 0}


def diagnostiquer_separabilite(donnees, max_epoques=10_000):
    """Test gratuit offert par le perceptron (bloc b049).

    - Si une époque passe sans erreur : les données sont séparables.
    - Si l'état (poids, biais) en fin d'époque revient à l'identique, le
      neurone rejouera les mêmes erreurs pour toujours. Il ferait donc une
      infinité d'erreurs, ce que le théorème de Novikoff interdit pour des
      données séparables : on a une preuve de non-séparabilité.
    """
    poids = [0] * len(donnees[0][0])
    biais = 0
    vus = {}
    for epoque in range(1, max_epoques + 1):
        erreurs = 0
        for x, cible in donnees:
            erreur = cible - predire(poids, biais, x)
            if erreur != 0:
                erreurs += 1
                poids = [w + erreur * xi for w, xi in zip(poids, x)]
                biais += erreur
        resultat = {"epoque": epoque, "poids": poids, "biais": biais,
                    "deja_vu": None}
        if erreurs == 0:
            resultat["verdict"] = "séparable"
            return resultat
        etat = (tuple(poids), biais)
        if etat in vus:
            resultat["verdict"] = "non séparable"
            resultat["deja_vu"] = vus[etat]
            return resultat
        vus[etat] = epoque
    return {"epoque": max_epoques, "poids": poids, "biais": biais,
            "deja_vu": None, "verdict": "indéterminé"}


# ----------------------------------------------------------------------
# Séparabilité linéaire
# ----------------------------------------------------------------------
def separe(table, w1, w2, b):
    """Vrai si la droite (w1, w2, b) classe correctement toute la table."""
    for (a, c), y in table.items():
        if (1 if w1 * a + w2 * c + b > 0 else 0) != y:
            return False
    return True


def compter_droites(table, crans):
    """Nombre de réglages de la grille qui séparent parfaitement la table."""
    return sum(separe(table, w1, w2, b)
               for w1 in crans for w2 in crans for b in crans)


def compter_fonctions_lineaires(n, poids_max):
    """Compte les fonctions logiques à n entrées qu'un neurone seul calcule.

    On essaie tous les poids entiers entre -poids_max et +poids_max. Pour
    chaque vecteur de poids, seuls comptent les seuils placés entre deux
    sommes distinctes : on les essaie tous. Chaque table de vérité obtenue
    est codée par un entier (un bit par ligne de la table).
    Renvoie (fonctions apprenables, nombre total de fonctions).
    """
    entrees = list(product((0, 1), repeat=n))
    tables = set()
    for poids in product(range(-poids_max, poids_max + 1), repeat=n):
        sommes = [somme_ponderee(x, poids) for x in entrees]
        distincts = sorted(set(sommes))
        # Le neurone répond 1 si somme > t, c'est-à-dire avec un biais -t.
        for t in [distincts[0] - 1] + distincts:
            masque = 0
            for i, s in enumerate(sommes):
                if s > t:
                    masque |= 1 << i
            tables.add(masque)
    return len(tables), 2 ** (2 ** n)
