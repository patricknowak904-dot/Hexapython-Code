# Exemple 35 — Solution : précision, rappel et F1 par dossier
# Sortie attendue :
# perso  précision 0.91 rappel 0.91 F1 0.91
# promo  précision 0.79 rappel 0.75 F1 0.77
# spam   précision 0.83 rappel 0.87 F1 0.85

# lignes = vrai dossier, colonnes = prédit
classes = ["perso", "promo", "spam"]
matrice = [
    [50, 3, 2],
    [4, 30, 6],
    [1, 5, 40],
]

def scores(k):
    vp = matrice[k][k]
    predits = sum(rang[k] for rang in matrice)
    reels = sum(matrice[k])
    precision = vp / predits
    rappel = vp / reels
    f1 = 2 * precision * rappel / (precision + rappel)
    return precision, rappel, f1

for k, nom in enumerate(classes):
    p, r, f = scores(k)
    ligne = f"{nom:6} précision {p:.2f} "
    ligne += f"rappel {r:.2f} F1 {f:.2f}"
    print(ligne)
