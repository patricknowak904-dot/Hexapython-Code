"""Chapitre 3 : la recherche d'un attribut (poche -> bol -> object)."""

from outils import bloc, titre


def la_fleche_class():
    """[b012] L'instance suit __class__ pour trouver ce qu'elle n'a pas."""
    bloc("b012", "La flèche __class__")

    class Joueur:
        jeu = "Donjon"
        def __init__(self, nom):
            self.nom = nom

    alice = Joueur("Alice")
    print(alice.__class__.__name__)
    print(alice.__class__ is Joueur)
    print(alice.jeu)  # trouvé... mais pas dans la poche d'alice
    print("jeu" in alice.__dict__)


def les_regles_de_recherche():
    """[b013] La règle simplifiée, sous forme de texte."""
    bloc("b013", "La recherche d'un attribut, version simplifiée")
    etapes = [
        "1. le __dict__ de l'instance (la poche)",
        "2. le __dict__ de la classe (le bol de l'entrée)",
        "3. les parents de la classe, jusqu'à object",
        "-> on s'arrête au premier étage qui contient le nom",
        "-> sinon : AttributeError",
    ]
    for etape in etapes:
        print(etape)


def le_dernier_etage_object():
    """[b014] __repr__ n'est écrit nulle part... sauf dans object."""
    bloc("b014", "Le dernier étage : object")

    class Joueur:
        jeu = "Donjon"

    alice = Joueur()
    print("__repr__" in alice.__dict__)
    print("__repr__" in Joueur.__dict__)
    print("__repr__" in object.__dict__)
    print(Joueur.__bases__)  # le parent qu'on n'a jamais écrit


def recherche_ratee():
    """[b015] Rien nulle part : Python lève AttributeError."""
    bloc("b015", "Une recherche ratée")

    class Joueur:
        jeu = "Donjon"

    alice = Joueur()
    print(alice.jeu)
    try:
        print(alice.niveau)
    except AttributeError as erreur:
        # On attrape l'erreur pour que le programme continue,
        # et on affiche le message que Python aurait montré.
        print(f"AttributeError: {erreur}")


def lancer():
    titre("Chapitre 3 - Où Python cherche-t-il un attribut ?")
    print("Image : les clés du matin, d'abord les poches, puis le bol de l'entrée.")
    la_fleche_class()
    les_regles_de_recherche()
    le_dernier_etage_object()
    recherche_ratee()
