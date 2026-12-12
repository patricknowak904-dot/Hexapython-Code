"""Petits outils d'affichage partagés par toutes les parties de l'épisode."""

from contextlib import contextmanager
from pathlib import Path

# Dossier des données, situé à côté de ce fichier (aucun chemin absolu écrit en dur).
DOSSIER_DONNEES = Path(__file__).resolve().parent / "donnees"

LARGEUR = 66


def titre_partie(texte):
    """Affiche un grand bandeau pour annoncer une partie de l'épisode."""
    print()
    print("#" * LARGEUR)
    print(f"#  {texte}")
    print("#" * LARGEUR)


def titre(bloc, texte):
    """Affiche un petit titre pour une démonstration, avec son numéro de bloc."""
    print()
    print(f"--- [{bloc}] {texte} ".ljust(LARGEUR, "-"))


@contextmanager
def erreur_attendue(*types_erreur):
    """Exécute un bout de code qui DOIT lever une erreur, et l'affiche.

    Dans la vidéo, certaines démonstrations se terminent par une exception.
    Ici on l'attrape pour que le programme continue jusqu'au bout.
    """
    try:
        yield
    except types_erreur as exc:
        print(f"  !! {type(exc).__name__} : {exc}")
    else:
        print("  !! aucune erreur levée (ce n'était pas prévu !)")
