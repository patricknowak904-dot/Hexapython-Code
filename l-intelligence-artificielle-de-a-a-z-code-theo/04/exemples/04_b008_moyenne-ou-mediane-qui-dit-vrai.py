# Exemple 4 — Moyenne ou médiane : qui dit vrai ?
# Sortie attendue :
# min    : 7.25
# max    : 512.33
# moyenne: 90
# médiane: 17

import statistics as st

fares = [7.25, 71.28, 7.92, 8.46,
         13.0, 80.0, 512.33, 21.08]
print('min    :', min(fares))
print('max    :', max(fares))
print('moyenne:', round(st.mean(fares)))
print('médiane:', round(st.median(fares)))
