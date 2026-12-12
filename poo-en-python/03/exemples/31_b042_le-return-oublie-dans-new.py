# Exemple 31 — Le return oublié dans __new__
# Sortie attendue :
# None
# <class 'NoneType'>

class Badge(str):
    def __new__(cls, texte):
        propre = texte.strip().upper()
        super().__new__(cls, propre)  # oubli du return

    def __init__(self, texte):
        print("__init__ appelé")

b = Badge("  vip ")
print(b)
print(type(b))
