# Défi 1 : Défi : le glacier en mini-batch

- Lots de 2 exemples
- 3000 époques
- Taux : 0.0001, 0.02, 0.1
- Verdict : diverge, trop lent ou ok
- Afficher w et b si ok

```python
X = [1, 2, 3, 4, 5, 6]        # heures de soleil
Y = [5, 8, 11, 14, 17, 20]    # cornets vendus (dizaines)

def entraine(taux, epoques=3000, taille=2):
    w, b = 0.0, 0.0
    # découper X et Y en lots de `taille`
    # gradient moyen sur chaque lot, puis un pas
    # w > 1e6 : diverge ; coût > 0.01 : trop lent
    ...

for taux in [0.0001, 0.02, 0.1]:
    print(taux, entraine(taux))
```
