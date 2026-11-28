# Exemple 27 — L'équipe réparée
# Sortie attendue :
# [] 0
# ['Alice'] 10
# ['membres', 'score']

class Equipe:
    def __init__(self):
        self.membres = []
        self.score = 0

    def ajouter(self, nom):
        self.membres.append(nom)
        self.score += 10

a = Equipe()
b = Equipe()
a.ajouter("Alice")
print(b.membres, b.score)
print(a.membres, a.score)
print(sorted(a.__dict__))
