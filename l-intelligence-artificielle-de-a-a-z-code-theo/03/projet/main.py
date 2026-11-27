"""HexaPython - L'Intelligence Artificielle de A à Z (Code & Théo).

Épisode 3 : Régression logistique & classification.
Lancez simplement : python main.py
Le programme déroule l'épisode bloc par bloc (les numéros bXXX renvoient
au script de la vidéo), puis il enregistre les graphiques dans sorties/.
"""
from pathlib import Path

import graphiques
import partie1_sigmoide
import partie2_entropie
import partie3_frontiere
import partie4_softmax
import partie5_metriques
import partie6_spambase
import partie7_pieges

# Dossier des graphiques, toujours à l'intérieur du projet
DOSSIER_SORTIES = Path(__file__).resolve().parent / "sorties"


def main():
    print("HexaPython - Épisode 3 : Régression logistique & classification")
    print("Objectif : un détecteur de spam à plus de 95 % sur des e-mails jamais vus.")
    partie1_sigmoide.lancer()
    modele_jouet = partie2_entropie.lancer()
    partie3_frontiere.lancer(modele_jouet)
    partie4_softmax.lancer()
    partie5_metriques.lancer()
    resultats_spam = partie6_spambase.lancer()
    partie7_pieges.lancer()
    fichiers = graphiques.lancer(DOSSIER_SORTIES, modele_jouet, resultats_spam)
    print()
    print("Graphiques enregistrés :")
    for chemin in fichiers:
        print(" -", chemin)
    print()
    print("Rendez-vous dans l'épisode 4 : préparation des données avec pandas !")


if __name__ == "__main__":
    main()
