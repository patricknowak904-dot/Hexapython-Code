# Exemple 15 — L'ordonnance automatique
# Sortie attendue :
# A : sous-apprentissage -> modèle plus riche
# B : sur-apprentissage -> L2 ou early stop
# C : bon équilibre -> on teste une seule fois

patients = {
    "A": ([0.90, 0.85, 0.84], [0.95, 0.90, 0.89]),
    "B": ([0.50, 0.10, 0.01], [0.60, 0.45, 0.70]),
    "C": ([0.60, 0.30, 0.20], [0.65, 0.35, 0.24]),
}
CIBLE = 0.30  # erreur acceptable

def diagnostic(train, val):
    ecart = val[-1] - train[-1]
    if train[-1] > CIBLE:
        return "sous-apprentissage", "modèle plus riche"
    if ecart > 0.1:
        return "sur-apprentissage", "L2 ou early stop"
    return "bon équilibre", "on teste une seule fois"

for nom, (train, val) in patients.items():
    maladie, remede = diagnostic(train, val)
    print(f"{nom} : {maladie} -> {remede}")
