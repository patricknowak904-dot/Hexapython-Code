# Exemple 5 — Supprimer les lignes incomplètes
# Sortie attendue :
# Au départ : 8
# Lignes complètes : 3
# Avec un âge : 7

passagers = [
    {"age": 22, "cabine": None, "port": "S"},
    {"age": 38, "cabine": "C85", "port": "C"},
    {"age": 26, "cabine": None, "port": "S"},
    {"age": 35, "cabine": "C123", "port": "S"},
    {"age": 35, "cabine": None, "port": "S"},
    {"age": None, "cabine": None, "port": "Q"},
    {"age": 54, "cabine": "E46", "port": "S"},
    {"age": 2, "cabine": None, "port": "S"},
]
complets = [p for p in passagers
            if None not in p.values()]
avec_age = [p for p in passagers
            if p["age"] is not None]
print("Au départ :", len(passagers))
print("Lignes complètes :", len(complets))
print("Avec un âge :", len(avec_age))
