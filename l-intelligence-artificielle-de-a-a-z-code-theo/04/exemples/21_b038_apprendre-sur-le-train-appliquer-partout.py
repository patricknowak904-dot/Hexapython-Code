# Exemple 21 — Apprendre sur le train, appliquer partout
# Sortie attendue :
# Réglages : {'med': 30.0, 'moy': 30.0, 'ecart': 10.0}
# Train : [-1.5, -0.5, 0.0, 0.5, 1.5]
# Test : [0.0, 2.0]

import statistics as st

train = [15, 25, None, 35, 45]
test = [None, 50]

def fit(ages):
    connus = [a for a in ages if a is not None]
    med = st.median(connus)
    plein = [med if a is None else a for a in ages]
    moy = sum(plein) / len(plein)
    var = sum((a - moy) ** 2 for a in plein) / len(plein)
    return {"med": med, "moy": moy, "ecart": var ** 0.5}

def transform(ages, p):
    plein = [p["med"] if a is None else a for a in ages]
    return [(a - p["moy"]) / p["ecart"] for a in plein]

p = fit(train)
print("Réglages :", p)
print("Train :", transform(train, p))
print("Test :", transform(test, p))
