"""Étape 9 (blocs b040 à b046) : mesurer l'impact de la préparation sur l'entraînement."""

import math

from donnees import sous_titre, titre
from pipeline import ETAPES, Bareme

TAUX_APPRENTISSAGE = 0.1   # le même pas pour toutes les étapes
NB_PASSES = 300            # le même nombre de passes pour toutes les étapes
SUIVI = 50                 # on note la perte toutes les 50 passes

# Scores de validation annoncés dans la vidéo, sur le vrai Titanic
REFERENCE_VIDEO = {'brut': 62, 'imputation': 66, 'encodage': 78, 'standard': 81}
LIBELLES = {
    'brut': 'données brutes (pclass, fare)',
    'imputation': '+ trous bouchés, cabine oui/non',
    'encodage': '+ sexe, port et titre encodés',
    'standard': '+ écrêtage et standardisation',
}


def sigmoide(z):
    """Sigmoïde numériquement stable, même pour des z énormes."""
    if z >= 0:
        return 1.0 / (1.0 + math.exp(-z))
    e = math.exp(z)
    return e / (1.0 + e)


def entrainer(X, y, taux=TAUX_APPRENTISSAGE, passes=NB_PASSES):
    """Régression logistique (celle de l'épisode 3), par descente de gradient complète.

    Renvoie les poids, le biais et l'historique de la perte moyenne.
    """
    n, n_col = len(X), len(X[0])
    w = [0.0] * n_col
    b = 0.0
    historique = []
    for passe in range(passes):
        gw = [0.0] * n_col
        gb = 0.0
        perte = 0.0
        for xi, yi in zip(X, y):
            p = sigmoide(b + sum(wj * xj for wj, xj in zip(w, xi)))
            erreur = p - yi
            gb += erreur
            for j in range(n_col):
                gw[j] += erreur * xi[j]
            perte -= math.log(max(p, 1e-12)) if yi == 1 else math.log(max(1 - p, 1e-12))
        if passe % SUIVI == 0 or passe == passes - 1:
            historique.append(perte / n)
        w = [wj - taux * g / n for wj, g in zip(w, gw)]
        b -= taux * gb / n
    return w, b, historique


def predire(w, b, X):
    return [1 if sigmoide(b + sum(wj * xj for wj, xj in zip(w, xi))) >= 0.5 else 0 for xi in X]


def exactitude(predictions, verites):
    """Pourcentage de bonnes prédictions."""
    return 100 * sum(int(p == v) for p, v in zip(predictions, verites)) / len(verites)


def demo_pentes():
    """b040 : les pentes du gradient avant et après standardisation."""
    tarif = [70, 10, 70, 10]
    femme = [1, 0, 1, 0]
    survie = [1, 0, 1, 0]

    def pente(col):
        # poids à zéro : p = 0.5 pour tout le monde
        total = sum((0.5 - y) * x for x, y in zip(col, survie))
        return total / len(col)

    def standard(col):
        m = sum(col) / len(col)
        v = sum((x - m) ** 2 for x in col) / len(col)
        return [(x - m) / v ** 0.5 for x in col]

    b1, b2 = pente(tarif), pente(femme)
    s1, s2 = pente(standard(tarif)), pente(standard(femme))
    print("Brut :", b1, b2, "rapport", b1 / b2)
    print("Standard :", s1, s2, "rapport", s1 / s2)


def evaluer_etapes(train, val):
    """Entraîne le MÊME modèle après chaque niveau de préparation et le juge sur la validation."""
    y_train = [p['survived'] for p in train]
    y_val = [p['survived'] for p in val]
    resultats = {}
    for etape in ETAPES:
        bareme = Bareme(etape).fit(train)  # barème appris sur l'entraînement seul
        X_train = bareme.transform(train)
        X_val = bareme.transform(val)
        w, b, historique = entrainer(X_train, y_train)
        resultats[etape] = {
            'bareme': bareme, 'w': w, 'b': b, 'historique': historique,
            'train': exactitude(predire(w, b, X_train), y_train),
            'val': exactitude(predire(w, b, X_val), y_val),
        }
    return resultats


def teaser_par_coeur(train, val):
    """b054 : un « modèle » qui apprend par cœur les identifiants des passagers."""
    memoire = {p['id']: p['survived'] for p in train}
    y_train = [p['survived'] for p in train]
    majoritaire = 1 if 2 * sum(y_train) > len(y_train) else 0
    score_train = exactitude([memoire[p['id']] for p in train], y_train)
    score_val = exactitude([memoire.get(p['id'], majoritaire) for p in val],
                           [p['survived'] for p in val])
    print(f"Modèle par cœur : {score_train:.0f} % sur l'entraînement, {score_val:.1f} % sur la validation.")


def lancer(train, val, test):
    titre('ÉTAPE 9 - Mesurer l\u2019impact : avant / après, même modèle (b040 à b046)')
    sous_titre('b040 · Les pentes du gradient, avant et après standardisation')
    demo_pentes()

    sous_titre('b041 · Avant / après sur la validation')
    print(f'Modèle : régression logistique, pas = {TAUX_APPRENTISSAGE}, {NB_PASSES} passes (toujours les mêmes)')
    resultats = evaluer_etapes(train, val)
    print(f"{'préparation':34}{'validation':>11}{'vidéo (vrai Titanic)':>23}")
    for etape in ETAPES:
        r = resultats[etape]
        print(f"{LIBELLES[etape]:34}{r['val']:>10.1f}%{REFERENCE_VIDEO[etape]:>22}%")
    gain = resultats['standard']['val'] - resultats['brut']['val']
    print(f'Écart total sur le jeu synthétique : {gain:+.1f} points, sans toucher au modèle.')
    print('(Données synthétiques : vos chiffres diffèrent de la vidéo. Ce qui compte, c\u2019est la démarche.)')

    sous_titre('Courbe de perte : données brutes contre données standardisées')
    for etape in ('brut', 'standard'):
        pertes = ' '.join(f'{x:.3f}' for x in resultats[etape]['historique'])
        print(f'{etape:9}: {pertes}')

    sous_titre('Les poids les plus forts du modèle préparé')
    r = resultats['standard']
    noms = r['bareme'].noms_colonnes()
    for nom, poids in sorted(zip(noms, r['w']), key=lambda c: -abs(c[1]))[:5]:
        print(f'  {nom:14}{poids:+.2f}')

    sous_titre('b042 · Le météorologue paresseux')
    y_train = [p['survived'] for p in train]
    y_val = [p['survived'] for p in val]
    majoritaire = 1 if 2 * sum(y_train) > len(y_train) else 0
    base = exactitude([majoritaire] * len(val), y_val)
    print(f"Toujours répondre « n'a pas survécu » : {base:.1f} % sur la validation.")
    print('Un score ne veut rien dire tant qu\u2019on ne l\u2019a pas comparé à cette réponse paresseuse.')

    sous_titre('b045 · Combien de coups d\u2019œil à la validation ?')
    print(f'Validation consultée {len(resultats)} fois (une par étape) : sans danger.')
    print('Le test, lui, est resté sous scellés.')

    sous_titre('b046 · Entraînement contre validation')
    print(f"train      : {r['train']:.0f} %")
    print(f"validation : {r['val']:.0f} %")

    sous_titre('L\u2019enveloppe scellée : on ouvre le test, une seule fois')
    X_test = r['bareme'].transform(test)
    score_test = exactitude(predire(r['w'], r['b'], X_test), [p['survived'] for p in test])
    print(f'test : {score_test:.1f} % (le seul juge jamais consulté pendant nos choix)')
