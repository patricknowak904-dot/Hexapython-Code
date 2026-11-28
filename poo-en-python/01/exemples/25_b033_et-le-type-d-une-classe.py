# Exemple 25 — Et le type d'une classe ?
# Sortie attendue :
# <class 'type'>
# <class 'type'>
# <class 'type'>
# True
# True

class Joueur:
    pass

print(type(Joueur))
print(type(int))
print(type(type))
print(isinstance(Joueur, type))
print(isinstance(Joueur, object))
