# Défi 1 : Défi : que vaut b ?

- Suis la recherche étage par étage
- Prédis b.membres
- Prédis b.score

```python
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
```
