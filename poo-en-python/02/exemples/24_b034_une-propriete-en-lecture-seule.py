# Exemple 24 — Une propriété en lecture seule
# Sortie attendue :
# FR-001
# AttributeError
# FR-001

class CompteBancaire:
    def __init__(self, numero):
        self._numero = numero

    @property
    def numero(self):
        return self._numero

c = CompteBancaire("FR-001")
print(c.numero)
try:
    c.numero = "FR-999"
except AttributeError as e:
    print(type(e).__name__)
print(c.numero)
