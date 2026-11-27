"""Partie 6 : le vrai détecteur de spam (blocs b041 à b050).

Le vrai fichier Spambase n'est pas téléchargé (pas de réseau) : on utilise
la copie synthétique de donnees_spambase.py. Les chiffres mesurés ici sont
donc proches de ceux de la vidéo, sans être identiques. Les chiffres de la
vidéo, obtenus sur le vrai fichier, sont rappelés à côté pour comparaison.
"""
import math

import numpy as np

from donnees_spambase import N_EMAILS, N_SPAMS, NOMS_MESURES, generer_spambase
from outils import f1, titre

# Chiffres de la vidéo (vrai Spambase, 921 e-mails de test) : (vp, fn, fp, vn)
CHIFFRES_VIDEO = {0.5: (345, 18, 22, 536), 0.8: (320, 43, 6, 552)}

# Bloc b047 : quatre poids arrondis pour suivre le calcul de tête
POIDS_LISIBLES = {"free": 1.5, "money": 2.0, "!": 1.0, "meeting": -2.5}
BIAIS_LISIBLE = -1.0
BOITE = {
    "promo_flash": {"free": 2},
    "reunion_lundi": {"meeting": 1, "!": 0.5},
    "gros_lot": {"money": 1, "free": 1, "!": 0.5},
}


def sigmoide_np(z):
    """Sigmoïde stable, version numpy (même astuce qu'au bloc b052)."""
    e = np.exp(-np.abs(z))
    return np.where(z >= 0, 1 / (1 + e), e / (1 + e))


def separer_un_sur_cinq(n):
    """Un e-mail sur cinq part au test, à intervalle régulier (bloc b043)."""
    test = [i for i in range(n) if i % 5 == 0]
    train = [i for i in range(n) if i % 5 != 0]
    return train, test


def tasser(X):
    """Le logarithme tasse les géants (b044). log(1 + v) laisse les zéros à zéro."""
    return np.log1p(X)


def perte_moyenne(X, y, w, b):
    """Entropie croisée moyenne, avec écrêtage par sécurité."""
    p = np.clip(sigmoide_np(X @ w + b), 1e-7, 1 - 1e-7)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def entrainer(X, y, epoques=200, taille=32, taux=0.1, graine=3):
    """Descente de gradient en mini-lots : gradient = moyenne de (p - y) x mesure."""
    rng = np.random.default_rng(graine)
    n, d = X.shape
    w = np.zeros(d)
    b = 0.0
    historique = [(0, perte_moyenne(X, y, w, b))]
    for epoque in range(1, epoques + 1):
        ordre = rng.permutation(n)
        for debut in range(0, n, taille):
            lot = ordre[debut:debut + taille]
            erreur = sigmoide_np(X[lot] @ w + b) - y[lot]
            w -= taux * (X[lot].T @ erreur) / len(lot)
            b -= taux * float(erreur.mean())
        if epoque % 50 == 0:
            historique.append((epoque, perte_moyenne(X, y, w, b)))
    return w, b, historique


def compter(y, probas, seuil):
    """Remplit le tableau à quatre cases : (vp, fn, fp, vn)."""
    pred = probas >= seuil
    vrai = y == 1
    vp = int(np.sum(vrai & pred))
    fn = int(np.sum(vrai & ~pred))
    fp = int(np.sum(~vrai & pred))
    vn = int(np.sum(~vrai & ~pred))
    return vp, fn, fp, vn


def metriques(vp, fn, fp, vn):
    """Exactitude, précision, rappel et F1 à partir des quatre cases."""
    total = vp + fn + fp + vn
    exactitude = (vp + vn) / total
    precision = vp / (vp + fp) if vp + fp else 0.0
    rappel = vp / (vp + fn) if vp + fn else 0.0
    return exactitude, precision, rappel, f1(precision, rappel)


def afficher_bilan(nom, comptes):
    """Affiche la matrice de confusion et les quatre métriques."""
    vp, fn, fp, vn = comptes
    exactitude, precision, rappel, score_f1 = metriques(*comptes)
    print(f"--- {nom}")
    print(f"spams   : {vp} attrapés / {fn} ratés")
    print(f"normaux : {fp} bloqués / {vn} livrés")
    print("e-mails de test :", vp + fn + fp + vn)
    print(f"exactitude : {exactitude:.1%}")
    print(f"précision  : {precision:.1%}")
    print(f"rappel     : {rappel:.1%}")
    print(f"F1         : {score_f1:.1%}")


def proba_spam_lisible(mail):
    """Somme pondérée, plus le biais, puis la sigmoïde (bloc b047)."""
    z = BIAIS_LISIBLE
    for mot, w in POIDS_LISIBLES.items():
        z += w * mail.get(mot, 0)
    return 1 / (1 + math.exp(-z))


def demo_verdicts():
    titre("b047 - Lire un e-mail et rendre un verdict (poids arrondis)")
    for nom, mail in BOITE.items():
        p = proba_spam_lisible(mail)
        verdict = "SPAM" if p >= 0.5 else "ok"
        print(f"{nom:<14} {p:.2f} {verdict}")


def lancer():
    titre("b041 / b042 - Spambase : 4601 e-mails, 57 mesures")
    X, y = generer_spambase()
    print("forme du tableau :", X.shape, "| spams :", int(y.sum()),
          f"({y.mean():.1%})")
    print("premières mesures :", ", ".join(NOMS_MESURES[:4]), "...")
    print("dernières mesures :", ", ".join(NOMS_MESURES[-5:]))
    print(f"plus longue suite de majuscules : jusqu'à {X[:, -2].max():.0f}")

    titre("b043 - Un e-mail sur cinq pour l'examen final")
    train, test = separer_un_sur_cinq(N_EMAILS)
    bas = list(range(N_EMAILS - len(test), N_EMAILS))
    print("piège évité : les 20 % du bas du fichier contiennent",
          int(y[bas].sum()), "spam")
    spam_test = int(y[test].sum())
    print("entraînement :", len(train))
    print("test :", len(test))
    print("spams dans le test :", spam_test)
    print("part de spam :", round(spam_test / len(test), 3))
    print("part globale :", round(N_SPAMS / N_EMAILS, 3))

    titre("b044 - Entraînement : 200 époques, mini-lots de 32, taux 0.1")
    X_train, y_train = tasser(X[train]), y[train]
    X_test, y_test = tasser(X[test]), y[test]
    w, b, historique = entrainer(X_train, y_train)
    for epoque, perte in historique:
        print(f"époque {epoque:3d} : perte d'entraînement {perte:.3f}")

    titre("b045 - Le moment de vérité, seuil 0.5")
    probas = sigmoide_np(X_test @ w + b)
    comptes_05 = compter(y_test, probas, 0.5)
    afficher_bilan("vidéo (vrai Spambase)", CHIFFRES_VIDEO[0.5])
    afficher_bilan("mesuré ici (Spambase synthétique)", comptes_05)
    exactitude = metriques(*comptes_05)[0]
    print("Plus de 95 % sur des e-mails jamais vus ?", exactitude > 0.95)

    titre("b046 - Comparaison avec le filtre paresseux")
    paresseux = float(np.mean(y_test == 0))
    print(f"« jamais spam » : {paresseux:.1%} d'exactitude, rappel 0 %")
    print(f"notre filtre    : {exactitude:.1%}")

    demo_verdicts()

    titre("b048 - Le courrier de George : ce que le modèle a vraiment appris")
    ordre = np.argsort(w)
    print("tire vers « normal » :",
          ", ".join(f"{NOMS_MESURES[j]} ({w[j]:+.2f})" for j in ordre[:5]))
    print("pousse vers « spam » :",
          ", ".join(f"{NOMS_MESURES[j]} ({w[j]:+.2f})" for j in ordre[::-1][:5]))
    print("-> « george » et « hp » trahissent l'origine des données.")

    titre("b049 - Monter le seuil à 0.8 : moins de vrais e-mails perdus")
    for source, tableau in (("vidéo", CHIFFRES_VIDEO),
                            ("ici", {s: compter(y_test, probas, s) for s in (0.5, 0.8)})):
        for seuil, (vp, fn, fp, vn) in tableau.items():
            _, p, r, score_f1 = metriques(vp, fn, fp, vn)
            print(f"[{source:5}] seuil {seuil} : P {p:.1%}  R {r:.1%}  "
                  f"F1 {score_f1:.1%}  vrais e-mails bloqués {fp}")

    titre("b050 - Le bon seuil dépend de qui lit le courrier")
    for seuil, usage in ((0.3, "anti-pièces jointes piégées (rappel)"),
                         (0.8, "boîte mail perso ou pro (précision)")):
        _, p, r, _ = metriques(*compter(y_test, probas, seuil))
        print(f"seuil {seuil} - {usage} : P {p:.1%}  R {r:.1%}")

    return {"probas": probas, "y": y_test, "w": w, "b": b, "comptes": comptes_05}
