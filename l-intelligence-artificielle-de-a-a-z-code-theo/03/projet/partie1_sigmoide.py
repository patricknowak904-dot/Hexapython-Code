"""Partie 1 : de la régression linéaire au classifieur (blocs b001 à b011)."""
from outils import sigmoide, titre

# Poids et biais choisis « à la main » au bloc b010
POIDS_MAIN = [1.5, 2.0, 0.03]  # part de "gratuit", part de "!", plus longue suite de majuscules
BIAIS_MAIN = -3.0


def score_exclamations(n_exclamations):
    """Régression linéaire de l'épisode 1 : un score qui sort de [0, 1]."""
    return 0.1 * n_exclamations - 0.2


def proba_spam_exclamations(n_exclamations):
    """Score linéaire puis sigmoïde : la régression avec un étage en plus."""
    z = 0.8 * n_exclamations - 2.4
    return sigmoide(z)


def decide(z, seuil=0.5):
    """Transforme un score en probabilité, puis en décision avec un seuil."""
    p = sigmoide(z)
    etiquette = "spam" if p >= seuil else "normal"
    return f"{p:.2f} -> {etiquette}"


def proba_spam_mesures(x, poids=POIDS_MAIN, biais=BIAIS_MAIN):
    """Somme pondérée des mesures, plus le biais, puis sigmoïde."""
    z = sum(w * xi for w, xi in zip(poids, x)) + biais
    return sigmoide(z)


def demo_score_lineaire():
    titre("b002 - Une droite ne donne pas une probabilité")
    for n in [0, 3, 8, 15]:
        print(n, "->", round(score_exclamations(n), 2))
    print("-> -20 % ou 130 % de spam : aucun sens pour une probabilité.")


def demo_sigmoide():
    titre("b004 / b005 - La sigmoïde écrase tout entre 0 et 1")
    for z in [-10, -2, 0, 2, 10]:
        print(z, round(sigmoide(z), 4))
    print(f"symétrie : sigmoide(2) + sigmoide(-2) = {sigmoide(2) + sigmoide(-2):.4f}")
    print(f"en réalité, sigmoide(10) = {sigmoide(10):.6f} : on frôle 1 sans le toucher")


def demo_proba_exclamations():
    titre("b007 - La sigmoïde branchée sur le score d'exclamations")
    for n in [0, 3, 8, 15]:
        print(n, "->", f"{proba_spam_exclamations(n):.3f}")
    print(f"15 exclamations : {proba_spam_exclamations(15):.9f} (toujours sous 1)")


def demo_seuil():
    titre("b008 - Un seuil à 0.5 tranche : c'est le signe de z")
    for z in [-3.0, -0.4, 0.4, 3.0]:
        print(decide(z))


def demo_plusieurs_mesures():
    titre("b009 / b010 - Plusieurs mesures : une somme pondérée")
    mail_ami = [0.0, 0.1, 4]
    mail_promo = [1.2, 0.9, 40]
    print(f"ami   : {proba_spam_mesures(mail_ami):.3f}")
    print(f"promo : {proba_spam_mesures(mail_promo):.3f}")
    print("(poids choisis à la main : le modèle n'a encore rien appris)")


def demo_chaine():
    titre("b011 / b001 - La chaîne : mesures -> score -> probabilité -> décision")
    for nom, mail in [("ami", [0.0, 0.1, 4]), ("promo", [1.2, 0.9, 40])]:
        p = proba_spam_mesures(mail)
        decision = "spam" if p >= 0.5 else "normal"
        print(f"{nom:<6} p = {p:.3f} -> {decision}")


def lancer():
    demo_score_lineaire()
    demo_sigmoide()
    demo_proba_exclamations()
    demo_seuil()
    demo_plusieurs_mesures()
    demo_chaine()
