# Exemple 5 — Mesurer le biais et la variance
# Sortie attendue :
# rigide    biais -4.0  variance 0.02
# par cœur  biais +0.0  variance 6.50

vrai = 10
rigide = [6.0, 6.2, 5.8, 6.0]
par_coeur = [13.0, 7.0, 12.0, 8.0]

def mesurer(preds):
    m = sum(preds) / len(preds)
    biais = m - vrai
    var = sum((p - m) ** 2 for p in preds) / len(preds)
    return biais, var

modeles = {"rigide": rigide, "par cœur": par_coeur}
for nom, preds in modeles.items():
    b, v = mesurer(preds)
    print(f"{nom:9} biais {b:+.1f}  variance {v:.2f}")
