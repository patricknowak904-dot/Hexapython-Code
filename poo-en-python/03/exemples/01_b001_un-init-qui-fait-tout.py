# Exemple 1 — Un __init__ qui fait tout
# Sortie attendue :
# 15
# 3

class Date:
    def __init__(self, valeur):
        if isinstance(valeur, str):
            a, m, j = map(int, valeur.split("-"))
        elif isinstance(valeur, tuple):
            a, m, j = valeur
        else:
            raise TypeError("format inconnu")
        self.annee, self.mois, self.jour = a, m, j

print(Date("2024-03-15").jour)
print(Date((2024, 3, 15)).mois)
