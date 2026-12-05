# Défi 1 : Défi : le thermostat protégé

- Consigne entre 5 et 30, sinon ValueError
- Validation dès le constructeur
- Historique des consignes acceptées
- Historique lisible mais non modifiable

```python
class Thermostat:
    def __init__(self, consigne):
        ...
    # consigne : entre 5 et 30
    # historique : lecture seule
```
