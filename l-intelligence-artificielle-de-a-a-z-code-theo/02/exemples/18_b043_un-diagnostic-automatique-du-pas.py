# Exemple 18 — Un diagnostic automatique du pas
# Sortie attendue :
# 1.5 -> ça diverge : pas divisé par 10
# 0.001 -> trop lent : pas multiplié par 3
# 0.1 -> bon réglage : on garde

def courbe(pas, x=2.0, n=4):
    couts = []
    for _ in range(n):
        couts.append(x * x)
        x = x - pas * 2 * x
    return couts

def diagnostic(couts):
    if couts[-1] > couts[0]:
        return "ça diverge : pas divisé par 10"
    baisse = (couts[0] - couts[-1]) / couts[0]
    if baisse < 0.5:
        return "trop lent : pas multiplié par 3"
    return "bon réglage : on garde"

for pas in [1.5, 0.001, 0.1]:
    print(pas, "->", diagnostic(courbe(pas)))
