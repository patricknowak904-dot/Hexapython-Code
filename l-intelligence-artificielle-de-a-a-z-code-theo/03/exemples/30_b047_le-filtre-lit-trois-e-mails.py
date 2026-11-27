# Exemple 30 — Le filtre lit trois e-mails
# Sortie attendue :
# promo_flash    0.88 SPAM
# reunion_lundi  0.05 ok
# gros_lot       0.95 SPAM

import math

# Quatre des 57 poids appris (fréquences en %)
poids = {"free": 1.5, "money": 2.0, "!": 1.0,
         "meeting": -2.5}
biais = -1.0

def proba_spam(mail):
    z = biais
    for mot, w in poids.items():
        z += w * mail.get(mot, 0)
    return 1 / (1 + math.exp(-z))

boite = {
    "promo_flash": {"free": 2},
    "reunion_lundi": {"meeting": 1, "!": 0.5},
    "gros_lot": {"money": 1, "free": 1, "!": 0.5},
}
for nom, mail in boite.items():
    p = proba_spam(mail)
    verdict = "SPAM" if p >= 0.5 else "ok"
    print(f"{nom:<14} {p:.2f} {verdict}")
