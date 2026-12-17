"""Tables de vérité des portes logiques, lues dans donnees/portes.csv."""
import csv
from pathlib import Path

# Le fichier de données est cherché à côté de ce module, dans le projet.
CHEMIN_CSV = Path(__file__).parent / "donnees" / "portes.csv"

# Ordre canonique des quatre cas possibles pour deux entrées.
ENTREES = [(0, 0), (0, 1), (1, 0), (1, 1)]


def charger_portes(chemin=CHEMIN_CSV):
    """Renvoie un dictionnaire {nom de porte: [cibles dans l'ordre ENTREES]}.

    L'ordre des portes est celui de leur première apparition dans le CSV.
    """
    tables = {}
    with open(chemin, newline="", encoding="utf-8") as fichier:
        for ligne in csv.DictReader(fichier):
            entree = (int(ligne["x1"]), int(ligne["x2"]))
            tables.setdefault(ligne["porte"], {})[entree] = int(ligne["cible"])
    return {nom: [table[e] for e in ENTREES] for nom, table in tables.items()}


def table_dict(cibles):
    """Format dictionnaire {(a, c): cible}, utilisé par separe()."""
    return dict(zip(ENTREES, cibles))


def table_liste(cibles):
    """Format liste [((a, c), cible), ...], utilisé pour l'entraînement."""
    return list(zip(ENTREES, cibles))
