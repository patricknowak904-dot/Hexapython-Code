"""Graphiques de l'épisode, enregistrés dans le dossier sorties/."""
import math
from pathlib import Path

import partie1_diagnostic as p1
import partie4_validation_croisee as p4
import partie5_early_stopping as p5
from modeles import fabrique_constante, fabrique_droite, fabrique_lagrange

DOSSIER_PROJET = Path(__file__).resolve().parent
DOSSIER_SORTIES = DOSSIER_PROJET / "sorties"


def charger_matplotlib():
    """Importe matplotlib en mode fichier (sans fenêtre), ou renvoie None."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        return plt
    except ImportError:
        return None


def enregistrer(plt, fig, nom):
    """Enregistre la figure dans sorties/ et libère la mémoire."""
    chemin = DOSSIER_SORTIES / nom
    fig.tight_layout()
    fig.savefig(chemin, dpi=100)
    plt.close(fig)
    return chemin


def figure_ajustements(plt):
    """b007 : les trois positions de la molette de capacité."""
    xs, ys = [0, 1, 2, 3, 4], [1, 4, 4, 8, 9]
    xt, yt = [0.5, 1.5, 2.5, 3.5], [2, 4, 6, 8]
    modeles = {
        "degré 0 (sous-apprentissage)": fabrique_constante(xs, ys),
        "degré 1 (bon compromis)": fabrique_droite(xs, ys),
        "degré 4 (sur-apprentissage)": fabrique_lagrange(xs, ys),
    }
    grille = [-0.2 + 4.4 * i / 199 for i in range(200)]
    fig, ax = plt.subplots(figsize=(8, 5))
    for nom, f in modeles.items():
        ax.plot(grille, [f(x) for x in grille], label=nom)
    ax.scatter(xs, ys, color="black", zorder=3, label="entraînement")
    ax.scatter(xt, yt, color="red", marker="x", zorder=3,
               label="test (vraie règle 2x + 1)")
    ax.set_ylim(-2, 12)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Trois modèles, du plus raide au plus souple")
    ax.legend()
    return enregistrer(plt, fig, "1_ajustements.png")


def courbes_silhouettes(nb_epoques=20):
    """Fabrique trois journaux typiques : rigide, par cœur, équilibré."""
    ep = list(range(1, nb_epoques + 1))
    sous_t = [0.6 + 0.3 * math.exp(-e / 3) for e in ep]
    sous_v = [t + 0.04 for t in sous_t]
    sur_t = [0.9 * math.exp(-e / 4) for e in ep]
    sur_v = [0.3 + 0.65 * math.exp(-e / 2.5) + 0.02 * e for e in ep]
    bon_t = [0.15 + 0.75 * math.exp(-e / 4) for e in ep]
    bon_v = [t + 0.02 + 0.06 * (1 - math.exp(-e / 4))
             for t, e in zip(bon_t, ep)]
    return ep, {"rigide": (sous_t, sous_v),
                "par coeur": (sur_t, sur_v),
                "équilibré": (bon_t, bon_v)}


def figure_silhouettes(plt):
    """b012 : la fiche des trois silhouettes de courbes."""
    ep, courbes = courbes_silhouettes()
    fig, axes = plt.subplots(1, 3, figsize=(13, 4), sharey=True)
    for ax, (nom, (train, valid)) in zip(axes, courbes.items()):
        ax.plot(ep, train, label="entraînement")
        ax.plot(ep, valid, label="validation")
        ax.set_title(f"{nom} : {p1.diagnostic(train, valid)}")
        ax.set_xlabel("époque")
        ax.legend()
    axes[0].set_ylabel("coût")
    return enregistrer(plt, fig, "2_trois_silhouettes.png")


def figure_validation_croisee(plt):
    """b028 : l'erreur de validation croisée dessine le creux biais-variance."""
    lambdas = [0, 1, 3, 10, 30, 100, 300, 1000, 3000]
    erreurs = [p4.erreur_cv(lam) for lam in lambdas]
    meilleur = lambdas[erreurs.index(min(erreurs))]
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.plot(lambdas, erreurs, marker="o")
    ax.axvline(meilleur, color="green", linestyle="--",
               label=f"meilleur lambda = {meilleur}")
    ax.set_xscale("symlog", linthresh=1)
    ax.set_xlabel("lambda")
    ax.set_ylabel("erreur moyenne sur les 3 plis")
    ax.set_title("Choisir lambda par validation croisée")
    ax.legend()
    return enregistrer(plt, fig, "3_validation_croisee.png")


def figure_early_stopping(plt):
    """b010 et b032 : l'écart qui se creuse, et l'époque à garder."""
    train, valid = p1.charger_journal()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))
    ep = list(range(1, len(train) + 1))
    ax1.plot(ep, train, marker="o", label="entraînement")
    ax1.plot(ep, valid, marker="o", label="validation")
    ax1.fill_between(ep, train, valid, alpha=0.15, label="écart")
    ax1.set_title("Journal b010 : les ciseaux s'ouvrent")
    ax1.set_xlabel("époque")
    ax1.set_ylabel("coût")
    ax1.legend()

    val = p5.VAL
    ep2 = list(range(1, len(val) + 1))
    meilleure = val.index(min(val)) + 1
    ax2.plot(ep2, val, marker="o", color="tab:orange", label="validation")
    ax2.axvline(meilleure, color="green", linestyle="--",
                label=f"époque gardée : {meilleure}")
    ax2.axvline(meilleure + 3, color="red", linestyle=":",
                label="arrêt (patience = 3)")
    ax2.set_title("Early stopping avec patience")
    ax2.set_xlabel("époque")
    ax2.legend()
    return enregistrer(plt, fig, "4_early_stopping.png")


def generer_tout():
    """Génère toutes les figures ; renvoie la liste des fichiers créés."""
    plt = charger_matplotlib()
    if plt is None:
        print("matplotlib n'est pas installé : graphiques ignorés.")
        return []
    DOSSIER_SORTIES.mkdir(exist_ok=True)
    chemins = [figure_ajustements(plt), figure_silhouettes(plt),
               figure_validation_croisee(plt), figure_early_stopping(plt)]
    for chemin in chemins:
        print("Graphique enregistré :", chemin.relative_to(DOSSIER_PROJET).as_posix())
    return chemins
