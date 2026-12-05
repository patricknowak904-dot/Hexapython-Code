# Exemple 19 — Deux plafonds, zéro collision
# Sortie attendue :
# 500
# 22950
# ['_CompteBancaire__plafond', '_Livret__plafond']

class CompteBancaire:
    def __init__(self):
        self.__plafond = 500

    def plafond_retrait(self):
        return self.__plafond


class Livret(CompteBancaire):
    def __init__(self):
        super().__init__()
        self.__plafond = 22950

    def plafond_depot(self):
        return self.__plafond


livret = Livret()
print(livret.plafond_retrait())
print(livret.plafond_depot())
print(sorted(vars(livret)))
