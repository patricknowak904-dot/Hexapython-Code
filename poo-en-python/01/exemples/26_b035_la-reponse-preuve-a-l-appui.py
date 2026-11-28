# Exemple 26 — La réponse, preuve à l'appui
# Sortie attendue :
# ['Alice'] 0
# {'score': 10}
# ['Alice']

class Equipe:
    membres = []
    score = 0

    def ajouter(self, nom):
        self.membres.append(nom)
        self.score += 10

a = Equipe()
b = Equipe()
a.ajouter("Alice")
print(b.membres, b.score)
print(a.__dict__)
print(Equipe.membres)
