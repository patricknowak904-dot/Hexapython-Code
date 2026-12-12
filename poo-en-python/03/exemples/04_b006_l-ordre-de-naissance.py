# Exemple 4 — L'ordre de naissance
# Sortie attendue :
# __new__ : on fabrique l'objet
# __init__ : on le décore en bleu
# bleu

class Vase:
    def __new__(cls, *args):
        print("__new__ : on fabrique l'objet")
        return super().__new__(cls)

    def __init__(self, couleur):
        print("__init__ : on le décore en", couleur)
        self.couleur = couleur

v = Vase("bleu")
print(v.couleur)
