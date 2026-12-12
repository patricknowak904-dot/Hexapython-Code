# Exemple 5 — Quand __init__ n'est jamais appelé
# Sortie attendue :
# 42 <class 'int'>

class Bizarre:
    def __new__(cls):
        return 42

    def __init__(self):
        print("jamais appelé")

x = Bizarre()
print(x, type(x))
