# Exemple 12 — Le piège du constructeur statique
# Sortie attendue :
# Point
# PointEspace
# 3

class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    @staticmethod
    def depuis_tuple(t):
        return Point(t[0], t[1])

    @classmethod
    def from_tuple(cls, t):
        return cls(*t)

class PointEspace(Point):
    def __init__(self, x, y, z=0):
        super().__init__(x, y)
        self.z = z

p1 = PointEspace.depuis_tuple((1, 2))
p2 = PointEspace.from_tuple((1, 2, 3))
print(type(p1).__name__)
print(type(p2).__name__)
print(p2.z)
