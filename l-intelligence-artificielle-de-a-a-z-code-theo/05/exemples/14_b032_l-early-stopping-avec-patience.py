# Exemple 14 — L'early stopping avec patience
# Sortie attendue :
# époque  1 : 0.90 attente=0
# époque  2 : 0.62 attente=0
# époque  3 : 0.45 attente=0
# époque  4 : 0.38 attente=0
# époque  5 : 0.35 attente=0
# époque  6 : 0.34 attente=0
# époque  7 : 0.36 attente=1
# époque  8 : 0.39 attente=2
# époque  9 : 0.43 attente=3
# stop ! on garde l'époque 6

val = [0.90, 0.62, 0.45, 0.38, 0.35, 0.34,
       0.36, 0.39, 0.43, 0.48, 0.54]
patience = 3
meilleur = float("inf")
epoque_meilleure = 0
attente = 0

for e, cout in enumerate(val, start=1):
    if cout < meilleur:
        meilleur = cout
        epoque_meilleure = e
        attente = 0
    else:
        attente += 1
    print(f"époque {e:2d} : {cout:.2f} attente={attente}")
    if attente >= patience:
        print("stop ! on garde l'époque", epoque_meilleure)
        break
