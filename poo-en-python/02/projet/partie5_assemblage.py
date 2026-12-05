"""Partie 5 : la classe finale en action (blocs b031 et b032)."""

from compte_bancaire import Livret
from outils import demontrer, titre_partie


def demo_b031_version_finale():
    """Le parent retrouve son plafond, la propriété protège le solde."""
    livret = Livret(100)
    livret.deposer(400)
    livret.retirer(300)
    print(livret.solde)
    for montant in (600, 250):
        try:
            livret.retirer(montant)
        except ValueError as e:
            print(e)


def demo_b032_rien_n_a_bouge():
    """Après le refus, le solde vaut toujours 200 : l'écriture n'a jamais eu lieu."""
    livret = Livret(100)
    livret.deposer(400)
    livret.retirer(300)
    try:
        livret.retirer(250)  # lecture 200, calcul -50, setter -> refus
    except ValueError as e:
        print("refusé :", e)
    print("solde après l'erreur :", livret.solde)
    # Les deux plafonds cohabitent, chacun dans son tiroir.
    print(sorted(vars(livret)))
    # Et le plafond du livret protège aussi les dépôts.
    try:
        livret.deposer(30000)
    except ValueError as e:
        print("refusé :", e)


def lancer():
    titre_partie("PARTIE 5 - Assemblage : la classe CompteBancaire finale")
    demontrer("b031", "CompteBancaire + Livret : tous les outils réunis",
              demo_b031_version_finale,
              ("200", "plafond de retrait dépassé", "solde négatif interdit"))
    demontrer("b032", "Le -= passe par la douane : rien n'a bougé",
              demo_b032_rien_n_a_bouge,
              ("refusé : solde négatif interdit",
               "solde après l'erreur : 200",
               "['_CompteBancaire__plafond', '_Livret__plafond', '_solde']",
               "refusé : plafond du livret atteint"))
