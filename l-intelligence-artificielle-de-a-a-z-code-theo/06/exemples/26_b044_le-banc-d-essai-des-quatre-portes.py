# Exemple 26 — Le banc d'essai des quatre portes
# Sortie attendue :
# ET      appris  w=(2, 1) b=-2
# OU      appris  w=(1, 1) b=0
# NON-ET  appris  w=(-2, -1) b=3
# XOR     échec   w=(-1, 0) b=1

def entrainer(table, epoques=20):
    w1, w2, b = 0, 0, 0
    for _ in range(epoques):
        erreurs = 0
        for x1, x2, cible in table:
            s = w1 * x1 + w2 * x2 + b
            sortie = 1 if s > 0 else 0
            e = cible - sortie
            if e != 0:
                erreurs += 1
                w1 += e * x1
                w2 += e * x2
                b += e
        if erreurs == 0:
            return w1, w2, b, "appris"
    return w1, w2, b, "échec"

portes = {
    "ET": [0, 0, 0, 1],
    "OU": [0, 1, 1, 1],
    "NON-ET": [1, 1, 1, 0],
    "XOR": [0, 1, 1, 0],
}
entrees = [(0, 0), (0, 1), (1, 0), (1, 1)]
for nom, cibles in portes.items():
    table = [e + (t,) for e, t in zip(entrees, cibles)]
    w1, w2, b, etat = entrainer(table)
    print(f"{nom:7} {etat:7} w=({w1}, {w2}) b={b}")
