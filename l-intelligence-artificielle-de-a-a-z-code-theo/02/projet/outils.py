"""Petits utilitaires d'affichage partagés par tous les modules."""

LARGEUR = 66


def titre(texte):
    """Affiche un grand titre de partie."""
    print()
    print("=" * LARGEUR)
    print(texte)
    print("=" * LARGEUR)


def sous_titre(texte):
    """Affiche le titre d'un bloc de l'épisode."""
    print()
    print(f"--- {texte} ---")
