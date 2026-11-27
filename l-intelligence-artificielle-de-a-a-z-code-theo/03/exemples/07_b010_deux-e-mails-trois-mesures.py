# Exemple 7 — Deux e-mails, trois mesures
# Sortie attendue :
# ami   : 0.064
# promo : 0.858

import math

def sigmoide(z):
    return 1 / (1 + math.exp(-z))

# Mesures : part de "gratuit", part de "!",
# plus longue suite de majuscules
poids = [1.5, 2.0, 0.03]
biais = -3.0

def proba_spam(x):
    z = sum(w * xi for w, xi in zip(poids, x)) + biais
    return sigmoide(z)

mail_ami = [0.0, 0.1, 4]
mail_promo = [1.2, 0.9, 40]
print(f"ami   : {proba_spam(mail_ami):.3f}")
print(f"promo : {proba_spam(mail_promo):.3f}")
