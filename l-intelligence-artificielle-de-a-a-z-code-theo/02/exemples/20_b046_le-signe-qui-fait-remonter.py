# Exemple 20 — Le signe qui fait remonter
# Sortie attendue :
# 0 5.76
# 1 8.29
# 2 11.94

x = 2.0      # position de départ, coût = x²
pas = 0.1
for etape in range(3):
    pente = 2 * x
    x = x + pas * pente   # oups : + au lieu de -
    print(etape, round(x * x, 2))
