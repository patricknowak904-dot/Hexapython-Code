"""Partie 3 - Les constructeurs alternatifs et la validation centralisée.

Blocs [b018] à [b027] de l'épisode.
"""

import json

from date_complete import Date as DateComplete
from outils import DOSSIER_DONNEES, erreur_attendue, titre, titre_partie


def demo_validation_unique():
    """[b018] Deux portes, une seule règle : tout passe par __init__."""
    titre("b018", "Une seule règle de validation pour toutes les portes")

    class Date:
        def __init__(self, annee, mois, jour):
            if not 1 <= mois <= 12:
                raise ValueError(f"mois invalide : {mois}")
            self.annee, self.mois, self.jour = annee, mois, jour

        @classmethod
        def from_iso(cls, texte):
            a, m, j = (int(x) for x in texte.split("-"))
            return cls(a, m, j)

        @classmethod
        def from_tuple(cls, t):
            return cls(*t)

    print(Date.from_tuple((2024, 3, 15)).mois)
    with erreur_attendue(ValueError):
        Date.from_iso("2024-13-01")


def demo_cinq_naissances():
    """[b020] La promesse : cinq façons de naître, une seule date."""
    titre("b020", "La Date complète : cinq naissances, une seule porte")
    dates = [
        DateComplete(2024, 7, 14),
        DateComplete.from_iso("2024-07-14"),
        DateComplete.from_fr("14/07/2024"),
        DateComplete.from_tuple((2024, 7, 14)),
        DateComplete.from_dict({"annee": 2024, "mois": 7, "jour": 14}),
    ]
    print({d.iso() for d in dates})
    # Bonus : le module calendar connaît les années bissextiles.
    print("29/02/2024 :", DateComplete.from_fr("29/02/2024").iso())
    with erreur_attendue(ValueError):
        DateComplete.from_fr("29/02/2023")


def demo_trois_tentatives():
    """[b021] Trois portes, trois refus, le même message."""
    titre("b021", "Le treizième mois refusé par toutes les portes")

    class Date:
        def __init__(self, annee, mois, jour):
            if not 1 <= mois <= 12:
                raise ValueError(f"mois invalide : {mois}")
            self.annee, self.mois, self.jour = annee, mois, jour

        @classmethod
        def from_iso(cls, texte):
            a, m, j = texte.split("-")
            return cls(int(a), int(m), int(j))

        @classmethod
        def from_tuple(cls, t):
            return cls(*t)

    for essai in (lambda: Date(2024, 13, 1),
                  lambda: Date.from_iso("2024-13-01"),
                  lambda: Date.from_tuple((2024, 13, 1))):
        try:
            essai()
        except ValueError as e:
            print("refusé :", e)


def demo_map_sans_lambda():
    """[b023] Point.from_tuple est une fonction prête à passer à map."""
    titre("b023", "Un constructeur alternatif passé directement à map")

    class Point:
        def __init__(self, x, y):
            self.x, self.y = x, y

        @classmethod
        def from_tuple(cls, couple):
            x, y = couple
            return cls(x, y)

    brut = [(0, 0), (3, 4), (-1, 2)]
    points = list(map(Point.from_tuple, brut))
    print([(p.x, p.y) for p in points])
    print(type(points[1]).__name__)


def demo_config():
    """[b024] / [b025] Une chaîne de traducteurs : fichier -> dict -> cls."""
    titre("b025", "Config.from_file : une chaîne de traducteurs")

    class Config:
        def __init__(self, hote, port):
            if not 0 < port < 65536:
                raise ValueError(f"port hors limites : {port}")
            self.hote, self.port = hote, port

        @classmethod
        def from_dict(cls, d):
            return cls(d.get("hote", "localhost"), int(d["port"]))

        @classmethod
        def from_file(cls, chemin):
            with open(chemin, encoding="utf-8") as f:
                return cls.from_dict(json.load(f))

    # Le fichier donnees/app.json est livré avec le projet : {"port": "8080"}
    cfg = Config.from_file(DOSSIER_DONNEES / "app.json")
    print(cfg.hote, cfg.port)
    print("type du port :", type(cfg.port).__name__)
    # Un mauvais réglage est arrêté au même endroit, quelle que soit sa source.
    with erreur_attendue(ValueError):
        Config.from_dict({"hote": "exemple", "port": "70000"})


def demo_fabrique():
    """[b026] / [b027] La fabrique choisit QUI naît, from_dict décide COMMENT."""
    titre("b027", "Fabrique + constructeurs alternatifs")

    class Cercle:
        def __init__(self, rayon):
            self.rayon = rayon

        @classmethod
        def from_dict(cls, d):
            return cls(d["rayon"])

    class Carre:
        def __init__(self, cote):
            self.cote = cote

        @classmethod
        def from_dict(cls, d):
            return cls(d["cote"])

    formes_connues = {"cercle": Cercle, "carre": Carre}

    def charger_forme(d):
        classe = formes_connues[d["type"]]
        return classe.from_dict(d)

    f = charger_forme({"type": "carre", "cote": 3})
    print(type(f).__name__, f.cote)

    # La même fabrique, nourrie par un fichier de données.
    with open(DOSSIER_DONNEES / "formes.json", encoding="utf-8") as fichier:
        descriptions = json.load(fichier)
    for forme in map(charger_forme, descriptions):
        print(" -", type(forme).__name__, vars(forme))


def lancer():
    """Déroule toute la partie 3."""
    titre_partie("Partie 3 - Constructeurs alternatifs")
    for demo in (
        demo_validation_unique,
        demo_cinq_naissances,
        demo_trois_tentatives,
        demo_map_sans_lambda,
        demo_config,
        demo_fabrique,
    ):
        demo()
