# Exemple 14 — Un seul billet de luxe écrase tous les autres
# Sortie attendue :
# [0.0, 0.13, 0.0, 0.09, 0.0, 1.0]

tarifs = [7.25, 71.28, 7.93, 53.1, 8.05, 512.33]
mini, maxi = min(tarifs), max(tarifs)
norm = [(t - mini) / (maxi - mini) for t in tarifs]
print([round(x, 2) for x in norm])
