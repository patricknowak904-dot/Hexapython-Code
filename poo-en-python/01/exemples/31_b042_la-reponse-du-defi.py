# Exemple 31 — La réponse du défi
# Sortie attendue :
# 1
# [10]
# instance
# classe

class Partie:
    niveau = 1
    scores = []

    def __init__(self, nom):
        self.nom = nom


def origine(obj, nom):
    if nom in obj.__dict__:
        return "instance"
    if nom in type(obj).__dict__:
        return "classe"
    return "plus haut"


p = Partie("p")
q = Partie("q")
p.niveau = 5
p.scores.append(10)
print(q.niveau)
print(q.scores)
print(origine(p, "niveau"))
print(origine(p, "scores"))
