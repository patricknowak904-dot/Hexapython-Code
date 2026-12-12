# Exemple 17 — Point.from_tuple, une fonction comme les autres
# Sortie attendue :
# [(0, 0), (3, 4), (-1, 2)]
# Point

class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    @classmethod
    def from_tuple(cls, couple):
        x, y = couple
        return cls(x, y)

brut = [(0, 0), (3, 4), (-1, 2)]
points = list(map(Point.from_tuple, brut))
print([(p.x, p.y) for p in points])
print(type(points[1]).__name__)
