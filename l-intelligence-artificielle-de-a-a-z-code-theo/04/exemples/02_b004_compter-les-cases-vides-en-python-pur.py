# Exemple 2 — Compter les cases vides en Python pur
# Sortie attendue :
# 8 passagers
# age : 2 manquant(s)
# embarked : 1 manquant(s)

import csv
import io

data = '''survived,pclass,sex,age,fare,embarked
0,3,male,22,7.25,S
1,1,female,38,71.28,C
1,3,female,26,7.92,S
0,3,male,,8.46,Q
1,2,male,,13.0,S
1,1,female,38,80.0,
1,1,female,35,512.33,C
0,3,male,2,21.08,S'''

rows = list(csv.DictReader(io.StringIO(data)))
print(len(rows), 'passagers')
for col in rows[0]:
    vides = sum(1 for r in rows if r[col] == '')
    if vides:
        print(col, ':', vides, 'manquant(s)')
