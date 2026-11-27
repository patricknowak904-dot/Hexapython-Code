# Exemple 13 — Déplacer le seuil
# Sortie attendue :
# seuil 0.5 -> 4 mails en indésirables
# seuil 0.8 -> 2 mails en indésirables

probas = [0.95, 0.81, 0.62, 0.55, 0.30, 0.12]
for seuil in [0.5, 0.8]:
    spams = [p for p in probas if p >= seuil]
    print(f"seuil {seuil} -> {len(spams)} mails en indésirables")
