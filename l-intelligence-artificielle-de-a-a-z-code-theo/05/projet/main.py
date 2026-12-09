"""HexaPython - L'IA de A à Z - Épisode 5 : Overfitting & Underfitting.

Point d'entrée : lance chaque démonstration dans l'ordre de l'épisode,
puis enregistre les graphiques dans le dossier sorties/.
"""
import graphiques
import partie1_diagnostic as p1
import partie2_biais_variance as p2
import partie3_regularisation as p3
import partie4_validation_croisee as p4
import partie5_early_stopping as p5
import partie6_protocole as p6

# (titre affiché, fonction de démonstration), dans l'ordre du script
SECTIONS = [
    ("b003 - L'élève qui apprend par cœur", p1.demo_eleve_par_coeur),
    ("b007 - Trois modèles, du plus raide au plus souple", p1.demo_trois_modeles),
    ("b010 - Le journal d'entraînement (fichier CSV)", p1.demo_journal),
    ("b013 - Diagnostiquer les trois silhouettes", p1.demo_diagnostic),
    ("b016 - Biais et variance : les flèches sur la cible", p2.demo_archers),
    ("Bonus - Biais et variance mesurés sur 2000 échantillons", p2.simulation_biais_variance),
    ("b019 - Pénalité L2 : le sage contre le fou", p3.demo_penalite_l2),
    ("b021 - Lambda tire le poids vers zéro", p3.demo_poids_ridge),
    ("b023 - L1 fait le ménage, L2 rabote", p3.demo_l1_l2),
    ("b024 - Elastic net : les deux pénalités ensemble", p3.demo_elastic_net),
    ("b026 - Les plis de la validation croisée", p4.demo_plis),
    ("b028 - Choisir lambda par validation croisée", p4.demo_choix_lambda),
    ("b032 - Early stopping avec patience", p5.demo_early_stopping),
    ("b036 - L'ordonnance automatique", p6.demo_ordonnance),
    ("b038 - Le piège des unités (et la standardisation)", p3.demo_unites),
    ("b040 - Correction du défi", p5.demo_correction_defi),
    ("b042 - Faut-il plus de données ? Courbe selon la taille", p6.demo_courbe_par_taille),
    ("b044 - Retour au patient du début", p6.demo_patient_initial),
    ("b047 - Les trois patients côte à côte", p6.demo_trois_patients),
]


def afficher_titre(texte):
    """Affiche un bandeau de section bien visible."""
    print()
    print("=" * 64)
    print(texte)
    print("=" * 64)


def main():
    print("HexaPython - L'IA de A à Z - Épisode 5 : Overfitting & Underfitting")
    for titre, demo in SECTIONS:
        afficher_titre(titre)
        demo()
    afficher_titre("Graphiques")
    graphiques.generer_tout()
    print()
    print("À retenir : on regarde le niveau ET l'écart des deux courbes,")
    print("un seul réglage à la fois, et le test reste sous clé jusqu'au bout.")


if __name__ == "__main__":
    main()
