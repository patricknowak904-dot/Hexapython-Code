"""Petits modèles écrits à la main, sans bibliothèque, réutilisés par
les démonstrations et les graphiques de l'épisode 5."""


def moyenne(valeurs):
    """Moyenne arithmétique d'une liste de nombres."""
    return sum(valeurs) / len(valeurs)


def fabrique_constante(xs, ys):
    """Degré 0 : répond toujours la moyenne des y (le poncho taille unique)."""
    m = moyenne(ys)
    return lambda x: m


def fabrique_droite(xs, ys):
    """Degré 1 : la meilleure droite au sens des moindres carrés."""
    mx, my = moyenne(xs), moyenne(ys)
    num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    den = sum((a - mx) ** 2 for a in xs)
    pente = num / den
    ordonnee = my - pente * mx
    return lambda x: pente * x + ordonnee


def fabrique_lagrange(xs, ys):
    """Polynôme d'interpolation de Lagrange : passe exactement par chaque
    point d'entraînement (le costume cousu sur un seul mannequin)."""
    def polynome(x):
        total = 0.0
        for k in range(len(xs)):
            terme = ys[k]
            for j in range(len(xs)):
                if j != k:
                    terme *= (x - xs[j]) / (xs[k] - xs[j])
            total += terme
        return total
    return polynome


def erreur_quadratique(f, X, Y):
    """Erreur quadratique moyenne (MSE) de la fonction f sur les points (X, Y)."""
    carres = [(f(a) - b) ** 2 for a, b in zip(X, Y)]
    return sum(carres) / len(carres)
