# Exemple 6 — Une classe est un objet
# Sortie attendue :
# <class 'type'>
# Joueur
# True

class Joueur:
    pass

print(type(Joueur))
print(Joueur.__name__)
Alias = Joueur
print(Alias is Joueur)
