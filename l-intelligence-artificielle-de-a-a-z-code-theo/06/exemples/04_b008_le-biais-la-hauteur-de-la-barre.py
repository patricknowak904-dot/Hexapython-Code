# Exemple 4 — Le biais : la hauteur de la barre
# Sortie attendue :
# motivé  : 1
# flemmard: 0

def decide(entrees, poids, biais):
    s = sum(x * w for x, w in zip(entrees, poids))
    return 1 if s + biais > 0 else 0

entrees = [1, 0, 1]
poids = [0.6, -0.9, 0.4]
print("motivé  :", decide(entrees, poids, -0.5))
print("flemmard:", decide(entrees, poids, -1.2))
