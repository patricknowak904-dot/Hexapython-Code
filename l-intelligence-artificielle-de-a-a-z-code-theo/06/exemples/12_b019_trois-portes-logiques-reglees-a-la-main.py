# Exemple 12 — Trois portes logiques réglées à la main
# Sortie attendue :
# ET     [0, 0, 0, 1]
# OU     [0, 1, 1, 1]
# NON-ET [1, 1, 1, 0]

def neurone(x1, x2, w1, w2, b):
    return 1 if w1 * x1 + w2 * x2 + b > 0 else 0

portes = {"ET": (1, 1, -1.5),
          "OU": (1, 1, -0.5),
          "NON-ET": (-1, -1, 1.5)}
for nom, (w1, w2, b) in portes.items():
    sorties = [neurone(a, c, w1, w2, b)
               for a in (0, 1) for c in (0, 1)]
    print(nom.ljust(6), sorties)
