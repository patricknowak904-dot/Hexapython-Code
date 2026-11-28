# Exemple 5 — Un objet porte ses attributs
# Sortie attendue :
# saluer
# 1
# {'compteur': 1}

def saluer():
    return "bonjour"

saluer.compteur = 0
saluer.compteur += 1
print(saluer.__name__)
print(saluer.compteur)
print(saluer.__dict__)
