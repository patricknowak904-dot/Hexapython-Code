"""HexaPython - L'IA de A à Z, épisode 4 : préparation des données.

Point d'entrée : python main.py
Le programme rejoue l'épisode dans l'ordre, du fichier brut jusqu'au score final.
Il ne demande aucune saisie clavier et n'utilise pas le réseau.
Les résultats sont identiques à chaque exécution, car toutes les graines sont fixées.
"""

import aberrantes
import decoupage
import defi
import echelles
import encodage
import experience
import exploration
import fuite
import manquantes
import pipeline
from donnees import generer_titanic, sous_titre, titre


def recapitulatif():
    """b053 : ce que l'on emporte."""
    titre('RÉCAPITULATIF (b053)')
    lignes = [
        "Trous : supprimer les lignes s'il y en a très peu, abandonner une colonne presque vide, sinon imputer par la médiane.",
        "Aberrantes : les repérer avec les quartiles, puis vérifier s'il s'agit d'une erreur ou d'un vrai cas rare avant d'y toucher.",
        "Catégories : les encoder en one-hot pour ne jamais inventer un ordre qui n'existe pas.",
        "Échelles : min-max quand les bornes sont nettes, standardisation dès que des extrêmes traînent.",
        "Découpage : en trois (entraînement, validation, test), et toujours en premier.",
        "Barème : tout ce qui se calcule s'apprend sur l'entraînement seul, puis s'applique partout sans être recalculé.",
    ]
    for ligne in lignes:
        print('-', ligne)


def bande_annonce(train, val):
    """b054 : le modèle trop parfait, sujet de l'épisode 5."""
    titre('BANDE-ANNONCE (b054) - le modèle trop parfait')
    experience.teaser_par_coeur(train, val)
    print("Cent pour cent à l'entraînement, puis la chute sur la validation : rendez-vous à l'épisode 5,")
    print('Overfitting et Underfitting.')


def main():
    print('HexaPython - Épisode 4 : Préparation des données (Data Preprocessing)')
    passagers = generer_titanic(graine=42)
    print(f'Jeu synthétique façon Titanic : {len(passagers)} passagers générés (graine 42).')
    print('Les chiffres du vrai fichier, cités dans la vidéo, sont affichés en référence.')

    exploration.lancer(passagers)
    manquantes.lancer(passagers)
    aberrantes.lancer(passagers)
    encodage.lancer(passagers)
    echelles.lancer()

    # On découpe ici, une fois pour toutes, AVANT d'apprendre le moindre réglage.
    train, val, test = decoupage.decouper_stratifie(passagers)
    fuite.lancer(passagers, train)
    decoupage.lancer(train, val, test)
    bareme = pipeline.lancer(train)
    experience.lancer(train, val, test)
    defi.lancer(train, val, test, bareme)

    recapitulatif()
    bande_annonce(train, val)
    sous_titre('Fin de l\u2019épisode 4')
    print('Le code du pipeline, le défi du tarif et sa solution sont dans ce dépôt.')


if __name__ == '__main__':
    main()
