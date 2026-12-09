"""Partie 6 - Le protocole et le retour au patient du début (b035 à b047)."""
import random


def demo_ordonnance():
    """b036 : une petite ordonnance automatique."""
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


# Données communes aux blocs b044 et b047
TRAIN = [(1, 0), (2, 0), (3, 0), (4, 1),
         (6, 1), (7, 1), (8, 1), (9, 1)]
TEST = [(1.5, 0), (2.5, 0), (3.5, 0), (4.5, 1),
        (5.5, 1), (6.5, 1), (7.5, 1), (9.5, 0)]


def taux(modele, donnees):
    """Pourcentage de bonnes réponses d'un modèle sur des couples (x, y)."""
    bons = sum(modele(x) == y for x, y in donnees)
    return 100 * bons / len(donnees)


def demo_patient_initial():
    """b044 : huit cases à remplir contre un seul réglage appris."""
    memoire = dict(TRAIN)  # 8 cases

    def par_coeur(x):
        return memoire.get(x, 0)

    def regle(t):  # 1 seul réglage
        return lambda x: 1 if x >= t else 0

    t = max(range(1, 11), key=lambda s: taux(regle(s), TRAIN))
    print("seuil appris :", t)
    modeles = [("par coeur", par_coeur), ("regle", regle(t))]
    for nom, m in modeles:
        a, b = taux(m, TRAIN), taux(m, TEST)
        print(f"{nom:9} | train {a:.0f} % | test {b:.0f} %")


def demo_trois_patients():
    """b047 : de la molette tout à gauche à la molette tout à droite."""
    memoire = dict(TRAIN)
    modeles = {
        "toujours 1": lambda x: 1,
        "par coeur": lambda x: memoire.get(x, 0),
        "seuil 4": lambda x: 1 if x >= 4 else 0,
    }
    for nom, m in modeles.items():
        a, b = taux(m, TRAIN), taux(m, TEST)
        print(f"{nom:10} | train {a:3.0f} % | test {b:3.0f} %")


def tirer_donnees(rng, n, bruit=0.1):
    """Fabrique n exemples : vraie règle x >= 5, avec 10 % d'étiquettes
    retournées (le bruit que personne ne peut deviner)."""
    donnees = []
    for _ in range(n):
        x = round(rng.uniform(0, 10), 1)
        y = 1 if x >= 5 else 0
        if rng.random() < bruit:
            y = 1 - y
        donnees.append((x, y))
    return donnees


def demo_courbe_par_taille(tailles=(10, 40, 160, 640, 2560), graine=7):
    """b042 : la courbe d'apprentissage en fonction du nombre d'exemples.

    Le modèle par cœur (variance) profite de chaque nouvel exemple :
    l'écart se referme. Le modèle « toujours 1 » (biais) ne bouge pas.
    """
    rng = random.Random(graine)
    test = tirer_donnees(rng, 1000)
    print("     n | toujours 1 train/test | par coeur train/test")
    for n in tailles:
        train = tirer_donnees(rng, n)
        memoire = dict(train)
        toujours_1 = lambda x: 1
        par_coeur = lambda x, m=memoire: m.get(x, 0)
        a1, b1 = taux(toujours_1, train), taux(toujours_1, test)
        a2, b2 = taux(par_coeur, train), taux(par_coeur, test)
        print(f"{n:6d} |   {a1:5.1f} % / {b1:5.1f} %   |"
              f"  {a2:5.1f} % / {b2:5.1f} %")
    print("Plus de données : remède contre la variance, inutile contre le biais.")
