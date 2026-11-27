"""Petits outils partagés par tout l'épisode : sigmoïde, softmax, pertes, métriques."""
import math


def titre(texte):
    """Affiche un bandeau de section pour suivre la progression de la vidéo."""
    print()
    print("=" * 70)
    print(texte)
    print("=" * 70)


def sigmoide(z):
    """Sigmoïde « naïve » de la vidéo : 1 / (1 + e^-z). Elle déborde si z << 0."""
    return 1 / (1 + math.exp(-z))


def sigmoide_stable(z):
    """Sigmoïde qui ne calcule jamais d'exponentielle énorme (bloc b052)."""
    if z >= 0:
        return 1 / (1 + math.exp(-z))
    e = math.exp(z)
    return e / (1 + e)


def softmax_naive(scores):
    """Softmax directe : elle déborde avec des scores autour de 1000 (bloc b023)."""
    exps = [math.exp(s) for s in scores]
    total = sum(exps)
    return [e / total for e in exps]


def softmax(scores):
    """Softmax stable : on retire le plus grand score avant l'exponentielle."""
    m = max(scores)
    exps = [math.exp(s - m) for s in scores]
    total = sum(exps)
    return [e / total for e in exps]


def bce(y, p):
    """Entropie croisée binaire pour une étiquette y (0 ou 1) et une probabilité p."""
    return -(y * math.log(p) + (1 - y) * math.log(1 - p))


def entropie_sure(y, p, eps=1e-7):
    """Entropie croisée avec écrêtage : p est coincée dans [eps, 1 - eps]."""
    p = min(max(p, eps), 1 - eps)
    return bce(y, p)


def f1(precision, rappel):
    """Moyenne harmonique de la précision et du rappel."""
    if precision + rappel == 0:
        return 0.0
    return 2 * precision * rappel / (precision + rappel)


def matrice_confusion(reel, predit):
    """Compte VP, FP, FN et VN pour deux listes d'étiquettes 0/1."""
    vp = fp = fn = vn = 0
    for r, p in zip(reel, predit):
        if r == 1 and p == 1:
            vp += 1
        elif r == 0 and p == 1:
            fp += 1
        elif r == 1 and p == 0:
            fn += 1
        else:
            vn += 1
    return vp, fp, fn, vn
