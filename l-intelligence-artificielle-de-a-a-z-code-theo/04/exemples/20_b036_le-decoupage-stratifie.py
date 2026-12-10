# Exemple 20 — Le découpage stratifié
# Sortie attendue :
# train : 623 passagers, 38.4 % de survivants
# val   : 133 passagers, 38.3 % de survivants
# test  : 135 passagers, 38.5 % de survivants

survivants, morts = 342, 549
s_train = round(survivants * 0.70)
m_train = round(morts * 0.70)
s_val = round(survivants * 0.15)
m_val = round(morts * 0.15)
s_test = survivants - s_train - s_val
m_test = morts - m_train - m_val

groupes = [
    ("train", s_train, m_train),
    ("val", s_val, m_val),
    ("test", s_test, m_test),
]
for nom, s, m in groupes:
    total = s + m
    taux = 100 * s / total
    print(f"{nom:5} : {total} passagers,", end=" ")
    print(f"{taux:.1f} % de survivants")
