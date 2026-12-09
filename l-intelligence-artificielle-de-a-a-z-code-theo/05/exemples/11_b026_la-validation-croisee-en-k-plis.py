# Exemple 11 — La validation croisée en k plis
# Sortie attendue :
# pli 1 : V....V....
# pli 2 : .V....V...
# pli 3 : ..V....V..
# pli 4 : ...V....V.
# pli 5 : ....V....V

n, k = 10, 5
for f in range(k):
    ligne = ""
    for i in range(n):
        ligne += "V" if i % k == f else "."
    print(f"pli {f + 1} : {ligne}")
