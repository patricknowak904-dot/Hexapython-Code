# Défi 1 : Défi : majorité et parité à trois entrées

- Majorité : 1 si au moins deux entrées valent 1
- Parité : 1 si le nombre de 1 est impair
- Adapter entrainer() à trois poids
- Pronostic avant de lancer le code

```python
from itertools import product

entrees = list(product([0, 1], repeat=3))
# Majorité : 1 si au moins deux entrées valent 1
majorite = [(x, ...) for x in entrees]
# Parité : 1 si le nombre de 1 est impair
parite = [(x, ...) for x in entrees]
# À vous : entrainer() avec trois poids, puis testez
```
