"""Démonstration de l'import étoile (bloc b020).

« from module import * » n'est autorisé qu'au niveau d'un module, pas à
l'intérieur d'une fonction. On l'écrit donc ici, tout en haut du fichier :
les noms ramenés deviennent les globales de ce module, qu'on inspecte
ensuite depuis partie3_underscores.py.
"""

from banque import *  # noqa: F401,F403  (import étoile volontaire)
