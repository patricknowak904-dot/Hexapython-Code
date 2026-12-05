"""Partie 6 : le défi Thermostat et sa solution (blocs b035 à b037)."""

from outils import demontrer, titre_partie
from thermostat import Thermostat, ThermostatNaif


def demo_b036_piege_liste_mutable():
    """Fouiller dans la boîte ne passe par aucun setter."""
    t = ThermostatNaif(19)
    t.historique.append(40)  # aucun setter appelé : on modifie le contenu
    print(t.historique)
    print("consigne réelle :", t.consigne)


def demo_b037_solution():
    """La solution montrée dans la vidéo."""
    t = Thermostat(19)
    t.consigne = 21
    try:
        t.consigne = 45
    except ValueError as e:
        print(e)
    print(t.consigne)
    print(t.historique)


def demo_b037_verifications():
    """On vérifie toutes les exigences du défi."""
    t = Thermostat(19)
    # 1. Impossible d'ajouter en douce : un tuple n'a pas de méthode append.
    try:
        t.historique.append(40)
    except AttributeError:
        print("append impossible sur un tuple")
    # 2. Impossible de remplacer l'historique : pas de setter.
    try:
        t.historique = ()
    except AttributeError:
        print("historique en lecture seule")
    # 3. Le constructeur passe lui aussi par la validation.
    try:
        Thermostat(3)
    except ValueError as e:
        print("constructeur :", e)
    # 4. L'historique interne est resté intact.
    print(t.historique)


def lancer():
    titre_partie("PARTIE 6 - Le défi : un Thermostat bien encapsulé")
    demontrer("b036", "Le piège : rendre la liste interne",
              demo_b036_piege_liste_mutable,
              ("[19, 40]", "consigne réelle : 19"))
    demontrer("b037", "La solution : historique renvoyé en tuple",
              demo_b037_solution,
              ("45 hors de 5..30", "21", "(19, 21)"))
    demontrer("b037", "Vérification des exigences du défi",
              demo_b037_verifications,
              ("append impossible sur un tuple",
               "historique en lecture seule",
               "constructeur : 3 hors de 5..30",
               "(19,)"))
