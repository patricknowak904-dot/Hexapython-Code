# Exemple 28 — Un détective : où vit cet attribut ?
# Sortie attendue :
# instance
# classe
# classe
# plus haut

class Joueur:
    jeu = "Donjon"

    def __init__(self, nom):
        self.nom = nom


def origine(obj, nom):
    if nom in obj.__dict__:
        return "instance"
    if nom in type(obj).__dict__:
        return "classe"
    return "plus haut"


alice = Joueur("Alice")
print(origine(alice, "nom"))
print(origine(alice, "jeu"))
print(origine(alice, "__init__"))
print(origine(alice, "__eq__"))
