"""Petits outils partagés par tous les chapitres de l'épisode."""


def titre(texte):
    """Affiche un grand titre de chapitre."""
    ligne = "=" * 70
    print()
    print(ligne)
    print(texte)
    print(ligne)


def bloc(reference, texte):
    """Affiche l'en-tête d'un exemple, avec la référence du bloc de la vidéo."""
    print()
    print(f"--- [{reference}] {texte} ---")


def origine(obj, nom):
    """Indique où vit l'attribut `nom` pour l'objet `obj` (outil « détective »).

    - "instance"  : dans la poche de l'objet (son __dict__) ;
    - "classe"    : dans le __dict__ de sa classe exacte ;
    - "plus haut" : chez un parent, ou chez object au bout de la chaîne.
    """
    if nom in obj.__dict__:
        return "instance"
    if nom in type(obj).__dict__:
        return "classe"
    return "plus haut"


def chemin_de_recherche(obj, nom):
    """Rejoue, en version simplifiée, la recherche d'un attribut par Python.

    Renvoie (etapes, trouve) :
    - etapes : la liste des étages visités, dans l'ordre ;
    - trouve : le nom de l'étage où l'attribut a été trouvé, ou None.

    Simplification volontaire : on ignore les descripteurs (property...),
    qui seront vus plus tard dans la saison.
    """
    etapes = ["instance"]
    if nom in getattr(obj, "__dict__", {}):
        return etapes, "instance"
    # __mro__ donne l'ordre des classes : la classe, ses parents, puis object.
    for classe in type(obj).__mro__:
        etapes.append(classe.__name__)
        if nom in classe.__dict__:
            return etapes, classe.__name__
    return etapes, None
