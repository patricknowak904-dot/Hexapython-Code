"""Graphiques de l'épisode, enregistrés dans le dossier sorties/ du projet."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # aucun affichage à l'écran : on écrit des fichiers
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

DOSSIER_SORTIES = Path(__file__).resolve().parent / "sorties"


def _chemin(nom_fichier):
    """Crée le dossier sorties/ si besoin et renvoie le chemin du fichier."""
    DOSSIER_SORTIES.mkdir(exist_ok=True)
    return DOSSIER_SORTIES / nom_fichier


def tracer_courbes_cout(series, nom_fichier="courbes_cout.png"):
    """Une courbe de coût par taux d'apprentissage, en échelle logarithmique.

    series : dictionnaire {pas: liste des coûts}.
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    for pas, couts in series.items():
        ax.plot(range(len(couts)), couts, marker="o", markersize=3,
                label=f"pas = {pas}")
    ax.set_yscale("log")
    ax.set_xlabel("itération")
    ax.set_ylabel("coût (échelle logarithmique)")
    ax.set_title("Lire la courbe du coût pour choisir le pas")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    chemin = _chemin(nom_fichier)
    fig.savefig(chemin, dpi=120)
    plt.close(fig)
    return chemin


def tracer_montagne(altitude, trajet, fond=(2, 1), nom_fichier="montagne.png"):
    """La montagne en 3D et sa carte en relief, avec la course de la bille."""
    grille_x = np.linspace(-3, 5, 80)
    grille_y = np.linspace(-1, 4, 80)
    gx, gy = np.meshgrid(grille_x, grille_y)
    gz = altitude(gx, gy)
    tx = [p[0] for p in trajet]
    ty = [p[1] for p in trajet]
    tz = [altitude(x, y) for x, y in trajet]

    fig = plt.figure(figsize=(12, 5))

    # À gauche : la montagne en trois dimensions
    ax3d = fig.add_subplot(1, 2, 1, projection="3d")
    ax3d.plot_surface(gx, gy, gz, cmap="viridis", alpha=0.6)
    ax3d.plot(tx, ty, tz, color="red", marker="o", markersize=3)
    ax3d.set_xlabel("x (est)")
    ax3d.set_ylabel("y (nord)")
    ax3d.set_zlabel("altitude")
    ax3d.set_title("La bille dévale la montagne")

    # À droite : la carte en relief (lignes de niveau)
    ax2 = fig.add_subplot(1, 2, 2)
    niveaux = ax2.contour(gx, gy, gz, levels=20, cmap="viridis")
    ax2.clabel(niveaux, inline=True, fontsize=7)
    ax2.plot(tx, ty, "o-", color="red", markersize=3, label="trajet de la bille")
    ax2.plot(fond[0], fond[1], "k*", markersize=14, label="fond (2, 1)")
    ax2.set_xlabel("x (est)")
    ax2.set_ylabel("y (nord)")
    ax2.set_title("Vue de dessus : y se cale avant x")
    ax2.legend()

    fig.tight_layout()
    chemin = _chemin(nom_fichier)
    fig.savefig(chemin, dpi=120)
    plt.close(fig)
    return chemin
