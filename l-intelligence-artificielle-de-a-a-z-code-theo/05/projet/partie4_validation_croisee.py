"""Partie 4 - La validation croisée (blocs b025 à b030)."""

# Données du bloc b028 : six points, trois plis
xs = [1, 2, 3, 4, 5, 6]
ys = [1, 0, -1, 3, 0, 2]
k = 3


def demo_plis():
    """b026 : chaque donnée passe une fois en validation (V)."""
    n, nb_plis = 10, 5
    for f in range(nb_plis):
        ligne = ""
        for i in range(n):
            ligne += "V" if i % nb_plis == f else "."
        print(f"pli {f + 1} : {ligne}")


def entrainer(idx, lam):
    """Droite passant par zéro, régularisée L2, entraînée sur les indices idx."""
    sxy = sum(xs[i] * ys[i] for i in idx)
    sxx = sum(xs[i] ** 2 for i in idx)
    return sxy / (sxx + lam)


def erreur_cv(lam):
    """Erreur quadratique moyenne sur les k plis de validation."""
    total = 0
    for f in range(k):
        val = [i for i in range(len(xs)) if i % k == f]
        train = [i for i in range(len(xs)) if i % k != f]
        w = entrainer(train, lam)
        err = [(w * xs[i] - ys[i]) ** 2 for i in val]
        total += sum(err) / len(err)
    return total / k


def demo_choix_lambda():
    """b028 : la validation croisée trouve le creux, sans toucher au test."""
    scores = {}
    for lam in [0, 10, 100, 1000]:
        scores[lam] = erreur_cv(lam)
        print(f"lambda={lam:<5} erreur={scores[lam]:.2f}")
    print("meilleur lambda :", min(scores, key=scores.get))
