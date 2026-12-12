"""Partie 4 - Les objets immuables : __new__ reprend la vedette.

Blocs [b028] à [b039] de l'épisode.
"""

from outils import erreur_attendue, titre, titre_partie


def demo_fenetres_ouvertes():
    """[b028] La porte est gardée, mais les fenêtres sont ouvertes."""
    titre("b028", "Validée à la naissance... puis modifiée sans contrôle")

    class Date:
        def __init__(self, annee, mois, jour):
            if not 1 <= mois <= 12:
                raise ValueError(f"mois invalide : {mois}")
            self.annee, self.mois, self.jour = annee, mois, jour

    d = Date(2024, 7, 14)
    d.mois = 13
    print(d.mois)


def demo_setattr_bricolage():
    """[b030] __setattr__ qui refuse tout : ça marche, mais c'est contournable."""
    titre("b030", "Immuabilité par __setattr__ : le cadenas et sa clé")

    class Date:
        __slots__ = ("annee", "mois", "jour")

        def __init__(self, annee, mois, jour):
            object.__setattr__(self, "annee", annee)
            object.__setattr__(self, "mois", mois)
            object.__setattr__(self, "jour", jour)

        def __setattr__(self, nom, valeur):
            raise AttributeError(f"Date est immuable : {nom}")

    d = Date(2024, 3, 14)
    print(d.jour)
    with erreur_attendue(AttributeError):
        d.jour = 45
    # La clé accrochée à côté du cadenas : n'importe qui peut faire ceci.
    object.__setattr__(d, "jour", 45)
    print("Après contournement depuis l'extérieur :", d.jour)


class DateTuple(tuple):
    """[b031] Date immuable : la validation a lieu dans __new__."""

    __slots__ = ()

    def __new__(cls, annee, mois, jour):
        if not 1 <= mois <= 12:
            raise ValueError(f"mois invalide : {mois}")
        if not 1 <= jour <= 31:
            raise ValueError(f"jour invalide : {jour}")
        return super().__new__(cls, (annee, mois, jour))

    @property
    def annee(self):
        return self[0]

    @property
    def mois(self):
        return self[1]

    @property
    def jour(self):
        return self[2]


def demo_date_tuple():
    """[b031] Hériter de tuple et tout faire dans __new__."""
    titre("b031", "Date hérite de tuple, validation dans __new__")
    d = DateTuple(2024, 3, 14)
    print(d.annee, d.mois, d.jour)
    print(isinstance(d, tuple))
    with erreur_attendue(ValueError):
        DateTuple(2024, 3, 45)


def demo_tentative_triche():
    """[b032] Ni par indice, ni par nom : la mémoire d'un tuple ne se réécrit pas."""
    titre("b032", "Essayons de tricher")
    d = DateTuple(2024, 3, 14)
    print(d)
    with erreur_attendue(TypeError):
        d[2] = 45
    with erreur_attendue(AttributeError):
        d.jour = 45


def demo_avec_jour():
    """[b029] / [b033] Modifier = fabriquer un nouvel objet (méthode du potier)."""
    titre("b033", "Constructeur alternatif + avec_jour sur une date immuable")

    class Date(tuple):
        __slots__ = ()

        def __new__(cls, annee, mois, jour):
            if not 1 <= mois <= 12:
                raise ValueError(f"mois invalide : {mois}")
            return super().__new__(cls, (annee, mois, jour))

        @classmethod
        def from_iso(cls, texte):
            a, m, j = (int(x) for x in texte.split("-"))
            return cls(a, m, j)

        def avec_jour(self, jour):
            return type(self)(self[0], self[1], jour)

    d = Date.from_iso("2024-03-14")
    d2 = d.avec_jour(20)
    print(d, d2)
    print(d is d2)
    # La porte unique a déménagé dans __new__, mais elle garde toujours :
    with erreur_attendue(ValueError):
        Date.from_iso("2024-13-14")


def demo_slots_vides():
    """[b035] Sans __slots__ = (), une sous-classe de tuple garde un __dict__."""
    titre("b035", "__slots__ = () ferme la fuite")

    class DateFuyante(tuple):
        def __new__(cls, a, m, j):
            return super().__new__(cls, (a, m, j))

    class DateEtanche(tuple):
        __slots__ = ()

        def __new__(cls, a, m, j):
            return super().__new__(cls, (a, m, j))

    f = DateFuyante(2024, 3, 14)
    f.note = "anniversaire"
    print(f.note)
    print(hasattr(f, "__dict__"))
    print(hasattr(DateEtanche(2024, 3, 14), "__dict__"))
    with erreur_attendue(AttributeError):
        DateEtanche(2024, 3, 14).note = "anniversaire"


def demo_partage_sans_risque():
    """[b036] Partager un objet immuable ne fait courir aucun risque."""
    titre("b036", "Alice, Bob et la réunion partagée")

    class Date(tuple):
        __slots__ = ()

        def __new__(cls, a, m, j):
            return super().__new__(cls, (a, m, j))

        def decaler(self, jours):
            a, m, j = self
            return type(self)(a, m, j + jours)  # volontairement naïf

    reunion = Date(2024, 3, 14)
    agenda_alice = {"réunion": reunion}
    agenda_bob = {"réunion": reunion}
    agenda_bob["réunion"] = reunion.decaler(2)
    print(agenda_alice["réunion"])
    print(agenda_bob["réunion"])
    vacances = {reunion: "bureau fermé"}
    print(vacances[Date(2024, 3, 14)])


def demo_celsius():
    """[b037] Le même tour avec float : validation dans __new__."""
    titre("b037", "Celsius(float) et from_fahrenheit")

    class Celsius(float):
        __slots__ = ()

        def __new__(cls, valeur):
            if valeur < -273.15:
                raise ValueError("sous le zéro absolu")
            return super().__new__(cls, valeur)

        @classmethod
        def from_fahrenheit(cls, f):
            return cls((f - 32) * 5 / 9)

    t = Celsius.from_fahrenheit(212)
    print(t, type(t).__name__)
    print(t + 1, type(t + 1).__name__)
    # La règle du zéro absolu protège aussi les degrés Fahrenheit :
    with erreur_attendue(ValueError):
        Celsius.from_fahrenheit(-500)


def afficher_comparaison_et_recette():
    """[b038] / [b039] Les deux approches, puis la recette en quatre gestes."""
    titre("b038", "__setattr__ bloquant contre type figé + __new__")
    print("__setattr__ : simple, mais contournable et verbeux.")
    print("tuple/float + __new__ : garanti par le type, validé avant la naissance.")
    print("(prix à payer : l'objet se découpe et se parcourt comme un tuple)")
    titre("b039", "La recette d'une classe immuable")
    etapes = (
        "hériter du type natif qui porte les valeurs (tuple, float, int, str)",
        "ajouter __slots__ = () pour supprimer le __dict__",
        "tout valider dans __new__, puis return super().__new__(...)",
        "constructeurs alternatifs via cls, modifications via type(self)",
    )
    for numero, etape in enumerate(etapes, start=1):
        print(f"{numero}. {etape}")


def lancer():
    """Déroule toute la partie 4."""
    titre_partie("Partie 4 - Les objets immuables")
    for demo in (
        demo_fenetres_ouvertes,
        demo_setattr_bricolage,
        demo_date_tuple,
        demo_tentative_triche,
        demo_avec_jour,
        demo_slots_vides,
        demo_partage_sans_risque,
        demo_celsius,
        afficher_comparaison_et_recette,
    ):
        demo()
