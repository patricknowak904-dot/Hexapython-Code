"""Petits outils d'affichage communs à toutes les parties de l'épisode."""

import io
from contextlib import redirect_stdout

LARGEUR = 72

# Compteurs globaux : combien de démonstrations collent à la sortie annoncée.
_BILAN = {"conformes": 0, "differentes": 0}


def titre_partie(texte):
    """Affiche un grand bandeau pour séparer les parties de l'épisode."""
    print()
    print("=" * LARGEUR)
    print(f"  {texte}")
    print("=" * LARGEUR)


def demontrer(bloc, titre, fonction, attendu=None):
    """Exécute une démonstration, affiche sa sortie et la compare à l'annonce.

    bloc     : identifiant du bloc du script (ex. "b009")
    titre    : courte description de ce qu'on montre
    fonction : fonction sans argument qui fait des print
    attendu  : tuple des lignes annoncées à l'écran (None = rien à vérifier)
    """
    # On capture tout ce que la démonstration affiche.
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        fonction()
    lignes = tampon.getvalue().rstrip("\n").splitlines()

    print(f"\n[{bloc}] {titre}")
    print("-" * LARGEUR)
    for ligne in lignes:
        print(f"  | {ligne}")

    if attendu is None:
        return
    if lignes == list(attendu):
        _BILAN["conformes"] += 1
        print("  -> sortie conforme à l'épisode")
    else:
        _BILAN["differentes"] += 1
        print("  -> ATTENTION : sortie différente de celle annoncée :")
        for ligne in attendu:
            print(f"     attendu | {ligne}")


def bilan():
    """Renvoie une copie des compteurs de conformité."""
    return dict(_BILAN)
