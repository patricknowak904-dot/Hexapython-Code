# Exemple 25 — Le seuil fait pencher la balance
# Sortie attendue :
# seuil 0.3 : précision 0.71, rappel 1.00
# seuil 0.5 : précision 0.75, rappel 0.60
# seuil 0.8 : précision 1.00, rappel 0.40

def compte(reel, pred, r0, p0):
    return sum(1 for r, p in zip(reel, pred)
               if r == r0 and p == p0)

probas = [0.95, 0.85, 0.70, 0.60, 0.45,
          0.40, 0.30, 0.20, 0.10, 0.05]
reel = [1, 1, 0, 1, 1, 0, 1, 0, 0, 0]
for seuil in (0.3, 0.5, 0.8):
    pred = [1 if p >= seuil else 0 for p in probas]
    vp = compte(reel, pred, 1, 1)
    fp = compte(reel, pred, 0, 1)
    fn = compte(reel, pred, 1, 0)
    prec = vp / (vp + fp)
    rap = vp / (vp + fn)
    print(f"seuil {seuil} : précision {prec:.2f},",
          f"rappel {rap:.2f}")
