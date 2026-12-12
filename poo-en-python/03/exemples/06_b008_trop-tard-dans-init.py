# Exemple 6 — Trop tard dans __init__
# Sortie attendue :
# 3.14159

class Prix(float):
    def __init__(self, valeur):
        self = round(valeur, 2)

p = Prix(3.14159)
print(p)
