"""Partie 3 : frontière de décision et seuil (blocs b018 à b020)."""
import math

from outils import titre


def carte_frontiere(w1, w2, b, seuil=0.5):
    """Carte en caractères : S si la probabilité atteint le seuil, . sinon.

    Un seuil sur p équivaut à un seuil sur z : p >= s  <=>  z >= log(s / (1 - s)).
    Avec s = 0.5, on retrouve simplement le signe de z.
    """
    z_min = math.log(seuil / (1 - seuil))
    for liens in range(4, -1, -1):
        ligne = ""
        for excl in range(8):
            z = w1 * excl + w2 * liens + b
            ligne += "S" if z >= z_min else "."
        print(liens, ligne)
    print("  " + "".join(str(e) for e in range(8)))


def demo_seuil_indesirables():
    titre("b020 - Le seuil décide combien d'e-mails partent en indésirables")
    probas = [0.95, 0.81, 0.62, 0.55, 0.30, 0.12]
    for seuil in [0.5, 0.8]:
        spams = [p for p in probas if p >= seuil]
        print(f"seuil {seuil} -> {len(spams)} mails en indésirables")


def lancer(modele_jouet):
    titre("b018 - La frontière de décision : là où z = 0 (liens x exclamations)")
    carte_frontiere(1, 2, -6)
    print("-> 3 liens suffisent, alors qu'il faut 6 exclamations sans aucun lien.")

    titre("b019 - Monter le seuil à 0.8 fait glisser le cordeau, sans réentraîner")
    carte_frontiere(1, 2, -6, seuil=0.8)
    w1, w2, b = modele_jouet
    print(f"Frontière apprise au b017 : {w1:.2f} x exclamations"
          f" + {w2:.2f} x gratuit + {b:.2f} = 0")
    demo_seuil_indesirables()
