# Exemple 1 — Une épée pour un, une épée pour tous
# Sortie attendue :
# Alice ['épée']
# Bob ['épée']
# Chloé ['épée']
# David ['épée']

class Joueur:
    inventaire = []

    def __init__(self, nom):
        self.nom = nom

noms = ["Alice", "Bob", "Chloé", "David"]
equipe = [Joueur(n) for n in noms]
equipe[0].inventaire.append("épée")
for j in equipe:
    print(j.nom, j.inventaire)
