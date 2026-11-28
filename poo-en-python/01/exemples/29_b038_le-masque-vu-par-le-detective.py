# Exemple 29 — Le masque, vu par le détective
# Sortie attendue :
# classe Donjon
# instance Arène
# classe Donjon

class Joueur:
    jeu = "Donjon"


def origine(obj, nom):
    if nom in obj.__dict__:
        return "instance"
    if nom in type(obj).__dict__:
        return "classe"
    return "plus haut"


alice = Joueur()
print(origine(alice, "jeu"), alice.jeu)
alice.jeu = "Arène"
print(origine(alice, "jeu"), alice.jeu)
del alice.jeu
print(origine(alice, "jeu"), alice.jeu)
