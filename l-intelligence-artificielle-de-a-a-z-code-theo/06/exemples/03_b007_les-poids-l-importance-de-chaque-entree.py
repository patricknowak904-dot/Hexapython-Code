# Exemple 3 — Les poids : l'importance de chaque entrée
# Sortie attendue :
# somme pondérée : 1.0

entrees = [1, 0, 1]   # soleil, pluie, ami
poids = [0.6, -0.9, 0.4]
somme = 0
for x, w in zip(entrees, poids):
    somme += x * w
print("somme pondérée :", round(somme, 2))
