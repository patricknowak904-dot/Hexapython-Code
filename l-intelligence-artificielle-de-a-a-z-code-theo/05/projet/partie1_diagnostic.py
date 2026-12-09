"""Partie 1 - Reconnaître les deux maladies (blocs b003 à b013)."""
import csv
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent
FICHIER_JOURNAL = DOSSIER / "donnees" / "journal_entrainement.csv"


def demo_eleve_par_coeur():
    """b003 : un modèle qui range ses exemples dans un dictionnaire."""
    train = {12: "pair", 7: "impair", 30: "pair",
             15: "impair", 8: "pair", 21: "impair"}
    test = {4: "pair", 9: "impair", 16: "pair",
            33: "impair"}

    # Première version de l'épisode : train[x] plante sur une clé inconnue
    try:
        train[4]
    except KeyError as erreur:
        print("(version avec crochets : KeyError sur la clé", erreur, ")")

    def predire(x):
        # Version corrigée : get() répond "pair" quand aucune fiche n'existe
        return train.get(x, "pair")

    def score(donnees):
        bons = 0
        for x, y in donnees.items():
            if predire(x) == y:
                bons += 1
        return 100 * bons // len(donnees)

    print("Entraînement :", score(train), "%")
    print("Test :", score(test), "%")


def demo_trois_modeles():
    """b007 : constante, droite et polynôme de degré 4 sur cinq points bruités."""
    xs = [0, 1, 2, 3, 4]
    ys = [1, 4, 4, 8, 9]
    xt = [0.5, 1.5, 2.5, 3.5]
    yt = [2, 4, 6, 8]

    def constante(x):
        return sum(ys) / len(ys)

    def droite(x):
        mx = sum(xs) / len(xs)
        my = sum(ys) / len(ys)
        num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
        den = sum((a - mx) ** 2 for a in xs)
        pente = num / den
        return pente * x + (my - pente * mx)

    def polynome(x):
        total = 0
        for k in range(len(xs)):
            terme = ys[k]
            for j in range(len(xs)):
                if j != k:
                    terme *= (x - xs[j]) / (xs[k] - xs[j])
            total += terme
        return total

    def erreur(f, X, Y):
        carres = [(f(a) - b) ** 2 for a, b in zip(X, Y)]
        return round(sum(carres) / len(carres), 2)

    modeles = {"degré 0": constante, "degré 1": droite,
               "degré 4": polynome}
    for nom, f in modeles.items():
        print(nom, "| train :", erreur(f, xs, ys),
              "| test :", erreur(f, xt, yt))


def charger_journal(chemin=FICHIER_JOURNAL):
    """Lit le journal d'entraînement (coûts train / validation par époque)."""
    train, valid = [], []
    with open(chemin, newline="", encoding="utf-8") as fichier:
        for ligne in csv.DictReader(fichier):
            train.append(float(ligne["train"]))
            valid.append(float(ligne["valid"]))
    return train, valid


def demo_journal():
    """b010 : les deux coûts côte à côte, et l'écart qui raconte l'histoire."""
    train, valid = charger_journal()
    for i, (t, v) in enumerate(zip(train, valid), start=1):
        ecart = v - t
        print(f"ép {i} | train {t:.2f} | valid {v:.2f}"
              f" | écart {ecart:.2f}")
    meilleure = valid.index(min(valid)) + 1
    print("Point le plus bas de la validation : époque", meilleure)


def diagnostic(train, valid):
    """b013 : deux règles suffisent pour reconnaître les trois silhouettes.
    Les seuils 0.3 et 0.2 sont adaptés à notre échelle de coût."""
    t, v = train[-1], valid[-1]
    if t > 0.3:
        return "sous-apprentissage"
    if v - t > 0.2:
        return "sur-apprentissage"
    return "bon ajustement"


COURBES = {
    "rigide": ([0.9, 0.7, 0.6], [0.95, 0.74, 0.65]),
    "par coeur": ([0.9, 0.1, 0.02], [0.95, 0.5, 0.7]),
    "équilibré": ([0.9, 0.3, 0.15], [0.95, 0.35, 0.22]),
}


def demo_diagnostic():
    """b013 : un verdict par journal."""
    for nom, (train, valid) in COURBES.items():
        print(f"{nom:10} -> {diagnostic(train, valid)}")
