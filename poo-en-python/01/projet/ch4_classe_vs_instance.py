"""Chapitre 4 : attributs de classe vs d'instance, masquer, assigner vs muter."""

from outils import bloc, titre


def affectation_sur_instance():
    """[b016] Écrire sur une instance ne touche jamais la classe."""
    bloc("b016", "Le tableau et le carnet")

    class Joueur:
        pv = 100
        def __init__(self, nom):
            self.nom = nom

    alice = Joueur("Alice")
    bob = Joueur("Bob")
    alice.pv = 50  # le carnet d'alice
    print(alice.pv, bob.pv)
    print(alice.__dict__)
    print(bob.__dict__)
    Joueur.pv = 120  # le tableau : tout le monde le voit... sauf ceux qui ont un carnet
    print(alice.pv, bob.pv)
    del alice.pv  # on retire le carnet : alice relit le tableau
    print(alice.pv)


def resume_classe_vs_instance():
    """[b018] Le point, côte à côte."""
    bloc("b018", "Attribut de classe vs attribut d'instance")
    lignes = [
        ("", "de classe", "d'instance"),
        ("Où ?", "corps de la classe", "self.x dans __init__"),
        ("Combien ?", "un seul exemplaire", "un par objet"),
        ("Pour quoi ?", "constante, réglage", "nom, pv, inventaire"),
    ]
    for a, b, c in lignes:
        print(f"{a:<12}| {b:<20}| {c}")


def masquer_un_attribut():
    """[b019] L'affectation crée un attribut qui masque celui de la classe."""
    bloc("b019", "Masquer un attribut")

    class Joueur:
        pv = 100

    alice = Joueur()
    bob = Joueur()
    alice.pv = 80
    print(alice.pv, bob.pv)
    print(alice.__dict__)
    print(Joueur.pv)


def retirer_le_masque():
    """[b020] del supprime l'entrée de l'instance, la classe réapparaît."""
    bloc("b020", "Retirer le masque avec del")

    class Joueur:
        pv = 100

    alice = Joueur()
    alice.pv = 80
    print(alice.pv)
    del alice.pv
    print(alice.pv)
    print(alice.__dict__)


def assigner_ou_muter():
    """[b021] Les deux gestes : poser sa tasse ou sucrer la cafetière commune."""
    bloc("b021", "Assigner ou muter ?")

    class Bureau:
        cafetiere = ["café"]  # objet mutable partagé

    moi = Bureau()
    collegue = Bureau()
    moi.tasse = ["thé"]  # ASSIGNER : écrit dans l'objet de gauche
    moi.cafetiere.append("sucre")  # MUTER : lit (remonte à la classe) puis modifie
    print("tasse dans la poche de moi :", "tasse" in moi.__dict__)
    print("tasse chez le collègue    :", "tasse" in collegue.__dict__)
    print("cafetière du collègue     :", collegue.cafetiere)


def epee_expliquee():
    """[b022] Le mystère de l'épée, résolu."""
    bloc("b022", "Le mystère de l'épée")

    class Joueur:
        inventaire = []

    alice = Joueur()
    bob = Joueur()
    alice.inventaire.append("épée")  # lecture (remonte à la classe) + mutation
    print(bob.inventaire)
    print(alice.__dict__)  # aucun attribut personnel n'a été créé
    print(alice.inventaire is Joueur.inventaire)  # le même objet en mémoire


def epee_corrigee():
    """[b024] La correction : un inventaire par joueur, créé dans __init__."""
    bloc("b024", "Un chariot par personne")

    class Joueur:
        def __init__(self, nom):
            self.nom = nom
            self.inventaire = []  # une liste neuve à chaque création

    alice = Joueur("Alice")
    bob = Joueur("Bob")
    alice.inventaire.append("épée")
    print(alice.inventaire)
    print(bob.inventaire)
    print(alice.__dict__)


def lancer():
    titre("Chapitre 4 - Attributs de classe vs attributs d'instance")
    affectation_sur_instance()
    resume_classe_vs_instance()
    masquer_un_attribut()
    retirer_le_masque()
    print()
    print("Lecture : remonte la chaîne. Écriture avec = : reste dans l'objet visé.")
    assigner_ou_muter()
    epee_expliquee()
    print("Piège valable pour tout objet mutable : list, dict, set...")
    epee_corrigee()
