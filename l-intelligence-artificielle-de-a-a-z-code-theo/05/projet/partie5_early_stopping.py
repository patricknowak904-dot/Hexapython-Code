"""Partie 5 - L'early stopping (blocs b031 à b033, et le défi b039-b040)."""

# Coûts de validation relevés à la fin de chaque époque (bloc b032)
VAL = [0.90, 0.62, 0.45, 0.38, 0.35, 0.34,
       0.36, 0.39, 0.43, 0.48, 0.54]


def arret_precoce(val, patience=3):
    """Parcourt les coûts de validation et s'arrête après `patience`
    époques sans record. Renvoie l'époque à garder (le minimum)."""
    meilleur = float("inf")
    epoque_meilleure = 0
    attente = 0

    for e, cout in enumerate(val, start=1):
        if cout < meilleur:
            meilleur = cout
            epoque_meilleure = e  # ici, on sauvegarderait les poids
            attente = 0
        else:
            attente += 1
        print(f"époque {e:2d} : {cout:.2f} attente={attente}")
        if attente >= patience:
            print("stop ! on garde l'époque", epoque_meilleure)
            break
    return epoque_meilleure


def demo_early_stopping():
    """b032 : patience de trois époques."""
    arret_precoce(VAL, patience=3)


def demo_correction_defi():
    """b039-b040 : quelle époque garder, et quel écart obtient-on ?"""
    train = [0.80, 0.40, 0.20, 0.10, 0.05]
    val = [0.85, 0.50, 0.35, 0.40, 0.52]

    meilleure = val.index(min(val))
    ecart_fin = val[-1] - train[-1]
    ecart_best = val[meilleure] - train[meilleure]

    print("époque gardée :", meilleure + 1)
    print(f"écart à la fin : {ecart_fin:.2f}")
    print(f"écart gardé    : {ecart_best:.2f}")
