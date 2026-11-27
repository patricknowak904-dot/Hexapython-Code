"""Partie 7 : pièges numériques, limites et défi final (blocs b051 à b058)."""
import numpy as np

from outils import bce, entropie_sure, f1, sigmoide, sigmoide_stable, titre

# Défi b057 : lignes = vrai dossier, colonnes = dossier prédit
CLASSES_DEFI = ["perso", "promo", "spam"]
MATRICE_DEFI = [
    [50, 3, 2],
    [4, 30, 6],
    [1, 5, 40],
]


def scores_dossier(matrice, k):
    """Précision (colonne), rappel (ligne) et F1 du dossier k."""
    vp = matrice[k][k]
    predits = sum(rang[k] for rang in matrice)
    reels = sum(matrice[k])
    precision = vp / predits
    rappel = vp / reels
    return precision, rappel, f1(precision, rappel)


def exactitude_logistique(X, y, iterations=3000, taux=0.1):
    """Régression logistique en descente de gradient complète, renvoie l'exactitude."""
    w = np.zeros(X.shape[1])
    b = 0.0
    for _ in range(iterations):
        z = X @ w + b
        e = np.exp(-np.abs(z))
        p = np.where(z >= 0, 1 / (1 + e), e / (1 + e))
        erreur = p - y
        w -= taux * (X.T @ erreur) / len(y)
        b -= taux * float(erreur.mean())
    return float(np.mean(((X @ w + b) >= 0) == (y == 1)))


def demo_debordement_sigmoide():
    titre("b051 - Premier piège : la sigmoïde déborde à z = -1000")
    try:
        print(sigmoide(-1000))
    except OverflowError as erreur:
        print("OverflowError :", erreur)


def demo_sigmoide_stable():
    titre("b052 - La parade : retourner la fraction quand z < 0")
    for score in [-1000, -2, 0, 2, 1000]:
        print(score, round(sigmoide_stable(score), 4))


def demo_ecretage():
    titre("b053 / b054 - Deuxième piège : log(0), et la parade de l'écrêtage")
    try:
        print(bce(1, 0.0))
    except ValueError:
        print("plantage : log(0) n'existe pas")
    print(round(entropie_sure(1, 0.0), 2))
    print(round(entropie_sure(1, 0.9), 2))


def demo_anneau():
    titre("b055 - Limite : une frontière droite ne sépare pas un rond de son anneau")
    rng = np.random.default_rng(7)
    n = 400
    angles = rng.uniform(0, 2 * np.pi, n)
    centre = rng.random(n) < 0.5
    rayons = np.where(centre, rng.uniform(0, 1, n), rng.uniform(1.5, 2.5, n))
    X = np.column_stack([rayons * np.cos(angles), rayons * np.sin(angles)])
    y = centre.astype(float)
    print(f"spams au centre, normaux en anneau : {exactitude_logistique(X, y):.0%}"
          " d'exactitude avec une droite")
    X_courbe = np.column_stack([X, (X ** 2).sum(axis=1)])
    print(f"en ajoutant la mesure x1² + x2² : {exactitude_logistique(X_courbe, y):.0%}"
          " (plier la frontière, le travail des réseaux de neurones)")


def demo_check_list():
    titre("b056 - Check-list du classifieur")
    etapes = [
        "1. Regarder la répartition des classes (1 % de spams ? l'exactitude ment).",
        "2. Décider quelle erreur coûte le plus cher : spam qui passe ou message perdu.",
        "3. En déduire la métrique : précision, rappel, ou F1 pour l'équilibre.",
        "4. Entraîner avec l'entropie croisée, sigmoïde stable et écrêtage.",
        "5. Régler le seuil sur des e-mails mis de côté, jamais sur le test final.",
    ]
    for etape in etapes:
        print(etape)


def demo_defi():
    titre("b057 / b058 - Défi : précision, rappel et F1 sur trois dossiers")
    print("matrice (lignes = vrai dossier, colonnes = prédit) :")
    for nom, rang in zip(CLASSES_DEFI, MATRICE_DEFI):
        print(f"  {nom:6}", rang)
    print("total :", sum(sum(rang) for rang in MATRICE_DEFI), "e-mails")
    for k, nom in enumerate(CLASSES_DEFI):
        p, r, f = scores_dossier(MATRICE_DEFI, k)
        ligne = f"{nom:6} précision {p:.2f} "
        ligne += f"rappel {r:.2f} F1 {f:.2f}"
        print(ligne)
    print("-> une promo sur quatre se perd, dont six vers le spam.")


def lancer():
    demo_debordement_sigmoide()
    demo_sigmoide_stable()
    demo_ecretage()
    demo_anneau()
    demo_check_list()
    demo_defi()
