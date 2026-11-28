# Exemple 4 — Tout a un type
# Sortie attendue :
# <class 'int'>
# <class 'str'>
# <class 'function'>
# <class 'builtin_function_or_method'>

def saluer():
    return "bonjour"

print(type(42))
print(type("salut"))
print(type(saluer))
print(type(print))
