# Défi 1 : Défi : une Couleur immuable

- Hériter de tuple, avec __slots__ = ()
- Valider 0 à 255 dans __new__ seulement
- from_hex("#ff8000")
- from_floats(1.0, 0.5, 0.0)
- Aucune vérification dans les from_*

```python
class Couleur(tuple):
    __slots__ = ()

    def __new__(cls, r, g, b):
        ...  # valider puis construire

    @classmethod
    def from_hex(cls, texte):
        ...  # "#ff8000" -> cls(255, 128, 0)

    @classmethod
    def from_floats(cls, r, g, b):
        ...  # (1.0, 0.5, 0.0) -> cls(255, 128, 0)
```
