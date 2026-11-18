"""Partie 1 : la dérivée, ou la pente sous nos pieds (blocs b005 à b010)."""

from outils import titre, sous_titre


def altitude(x):
    """Un sentier en une dimension, dont le point le plus bas est en x = 3."""
    return (x - 3) ** 2


def pente_mesuree(x, h=0.0001):
    """Pente mesurée à tâtons : on avance d'un pas minuscule h et on compare."""
    return (altitude(x + h) - altitude(x)) / h


def pente_exacte(x):
    """Formule exacte : la dérivée de (x - 3)² vaut 2 fois (x - 3)."""
    return 2 * (x - 3)


def descente_1d(depart=0.0, pas=0.1, etapes=30):
    """Règle du randonneur : nouvelle position = ancienne - pas * pente.

    Renvoie la liste des couples (étape, position).
    """
    x = depart
    trajet = []
    for etape in range(1, etapes + 1):
        x = x - pas * pente_exacte(x)
        trajet.append((etape, x))
    return trajet


def conseil_du_signe(pente):
    """Traduit le signe de la pente en direction de marche."""
    if pente < 0:
        return "le terrain descend vers la droite : on part à droite"
    if pente > 0:
        return "le terrain monte vers la droite : on repart à gauche"
    return "sol parfaitement plat : le randonneur s'arrête tout seul"


def demo():
    titre("PARTIE 1 - La dérivée : la pente sous nos pieds")

    sous_titre("b006 - Mesurer la pente à tâtons")
    for x in [0, 3, 5]:
        print(x, round(pente_mesuree(x), 2))

    sous_titre("b007 - Le signe donne la direction")
    for x in [0, 3, 5]:
        p = pente_exacte(x)
        print(f"x = {x} | pente = {p:+d} | {conseil_du_signe(p)}")

    sous_titre("b009 - La règle du randonneur : 30 pas de 0.1 depuis x = 0")
    print("pente mesurée en 0 :", round(pente_mesuree(0), 2),
          "| formule exacte en 0 :", pente_exacte(0))
    trajet = descente_1d()
    for etape, x in trajet:
        if etape in (1, 2, 3, 10, 30):
            print(etape, round(x, 4))

    # Les pas raccourcissent tout seuls, parce que la pente s'aplatit.
    positions = [0.0] + [x for _, x in trajet]
    longueurs = [positions[i] - positions[i - 1] for i in range(1, len(positions))]
    print("longueur des pas n°1, 2, 3 et 30 :",
          [round(longueurs[i], 4) for i in (0, 1, 2, 29)])

    sous_titre("b010 - Le cœur de tout entraînement")
    print("1. mesurer la pente là où l'on est")
    print("2. faire un pas dans l'autre sens")
    print("3. recommencer jusqu'à ce que le sol soit plat")
