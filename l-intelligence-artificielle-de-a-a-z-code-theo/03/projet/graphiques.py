"""Graphiques de l'épisode, enregistrés en PNG dans le dossier sorties/."""
import matplotlib

matplotlib.use("Agg")  # pas de fenêtre : on écrit directement dans un fichier
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from partie2_entropie import X_JOUET, Y_JOUET  # noqa: E402


def _sigmoide_np(z):
    e = np.exp(-np.abs(z))
    return np.where(z >= 0, 1 / (1 + e), e / (1 + e))


def graphique_sigmoide(dossier):
    """La courbe en S, puis la droite qui sort de la cage face à la sigmoïde."""
    z = np.linspace(-10, 10, 400)
    n = np.linspace(0, 15, 200)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
    ax1.plot(z, _sigmoide_np(z), color="tab:blue")
    ax1.axhline(0.5, color="grey", linestyle="--", linewidth=1)
    ax1.axvline(0, color="grey", linestyle="--", linewidth=1)
    ax1.set_title("La sigmoïde : un toboggan en S")
    ax1.set_xlabel("score z")
    ax1.set_ylabel("probabilité")
    ax2.axhspan(0, 1, color="green", alpha=0.08, label="zone des probabilités")
    ax2.plot(n, 0.1 * n - 0.2, label="régression linéaire (b002)")
    ax2.plot(n, _sigmoide_np(0.8 * n - 2.4), label="sigmoïde (b007)")
    ax2.set_title("Score de spam selon les points d'exclamation")
    ax2.set_xlabel("points d'exclamation")
    ax2.legend()
    fig.tight_layout()
    fig.savefig(dossier / "01_sigmoide.png", dpi=100)
    plt.close(fig)
    return "sorties/01_sigmoide.png"


def graphique_frontiere(dossier, modele_jouet):
    """Probabilité apprise au b017 et frontière de décision (z = 0)."""
    w1, w2, b = modele_jouet
    xs = np.linspace(-0.5, 5.5, 200)
    ys = np.linspace(-0.5, 1.5, 120)
    grille_x, grille_y = np.meshgrid(xs, ys)
    probas = _sigmoide_np(w1 * grille_x + w2 * grille_y + b)
    fig, ax = plt.subplots(figsize=(7, 4))
    fond = ax.contourf(grille_x, grille_y, probas, levels=20, cmap="RdBu_r", alpha=0.7)
    fig.colorbar(fond, ax=ax, label="probabilité de spam")
    ax.contour(grille_x, grille_y, probas, levels=[0.5], colors="black")
    for (x1, x2), y in zip(X_JOUET, Y_JOUET):
        ax.scatter(x1, x2, s=120, marker="s" if y else "o",
                   color="darkred" if y else "navy", edgecolor="white")
    ax.set_xlabel("points d'exclamation")
    ax.set_ylabel("mot « gratuit »")
    ax.set_title("Frontière de décision (trait noir : p = 0.5)")
    fig.tight_layout()
    fig.savefig(dossier / "02_frontiere.png", dpi=100)
    plt.close(fig)
    return "sorties/02_frontiere.png"


def graphique_spam(dossier, resultats):
    """Précision et rappel selon le seuil, puis la matrice de confusion à 0.5."""
    probas, y = resultats["probas"], resultats["y"]
    seuils = np.linspace(0.05, 0.95, 91)
    precisions, rappels = [], []
    for s in seuils:
        pred = probas >= s
        vp = np.sum(pred & (y == 1))
        fp = np.sum(pred & (y == 0))
        fn = np.sum(~pred & (y == 1))
        precisions.append(vp / (vp + fp) if vp + fp else 1.0)
        rappels.append(vp / (vp + fn) if vp + fn else 0.0)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
    ax1.plot(seuils, precisions, label="précision")
    ax1.plot(seuils, rappels, label="rappel")
    for s in (0.5, 0.8):
        ax1.axvline(s, color="grey", linestyle="--", linewidth=1)
    ax1.set_xlabel("seuil")
    ax1.set_title("Le seuil fait pencher la balance")
    ax1.legend()
    vp, fn, fp, vn = resultats["comptes"]
    matrice = np.array([[vp, fn], [fp, vn]])
    ax2.imshow(matrice, cmap="Blues")
    for i in range(2):
        for j in range(2):
            ax2.text(j, i, str(matrice[i, j]), ha="center", va="center", fontsize=16)
    ax2.set_xticks([0, 1])
    ax2.set_xticklabels(["prédit spam", "prédit normal"])
    ax2.set_yticks([0, 1])
    ax2.set_yticklabels(["vrai spam", "vrai normal"])
    ax2.set_title("Matrice de confusion (seuil 0.5)")
    fig.tight_layout()
    fig.savefig(dossier / "03_detecteur_spam.png", dpi=100)
    plt.close(fig)
    return "sorties/03_detecteur_spam.png"


def lancer(dossier, modele_jouet, resultats_spam):
    """Crée le dossier sorties/ dans le projet et y enregistre les trois figures."""
    dossier.mkdir(parents=True, exist_ok=True)
    return [
        graphique_sigmoide(dossier),
        graphique_frontiere(dossier, modele_jouet),
        graphique_spam(dossier, resultats_spam),
    ]
