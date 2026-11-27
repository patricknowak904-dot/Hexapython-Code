# Exemple 18 — Entropie croisée catégorielle
# Sortie attendue :
# modèle A : 0.357
# modèle B : 2.303

import math

def perte(probas, vraie_classe):
    return -math.log(probas[vraie_classe])

classes = ["perso", "promo", "spam"]
vrai = classes.index("spam")
modele_a = [0.1, 0.2, 0.7]
modele_b = [0.6, 0.3, 0.1]
print(f"modèle A : {perte(modele_a, vrai):.3f}")
print(f"modèle B : {perte(modele_b, vrai):.3f}")
