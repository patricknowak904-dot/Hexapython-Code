# Exemple 17 — Mini-batch : l'entraînement complet
# Sortie attendue :
# mises à jour : 20000
# w = 2.0 | b = 1.0

# Location de vélo : 1 € au départ + 2 € par heure
heures = [0, 1, 2, 3, 4, 5, 6, 7]
prix = [1, 3, 5, 7, 9, 11, 13, 15]

w, b = 0.0, 0.0
pas = 0.01
taille = 2          # exemples par mini-lot
mises_a_jour = 0

for epoque in range(5000):
    for i in range(0, len(heures), taille):
        xs = heures[i:i + taille]
        ys = prix[i:i + taille]
        m = len(xs)
        ec = [w * x + b - y for x, y in zip(xs, ys)]
        dw = 2 / m * sum(e * x for e, x in zip(ec, xs))
        db = 2 / m * sum(ec)
        w -= pas * dw
        b -= pas * db
        mises_a_jour += 1

print("mises à jour :", mises_a_jour)
print("w =", round(w, 2), "| b =", round(b, 2))
