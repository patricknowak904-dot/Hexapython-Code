"""Figures de l'épisode, enregistrées dans le dossier sorties/ du projet."""
from pathlib import Path

from neurone import entrainer_perceptron, marche, relu, seuil, sigmoide
from portes import ENTREES, charger_portes, table_liste

DOSSIER = Path(__file__).parent / "sorties"


def generer_figures():
    """Crée les trois figures et renvoie la liste de leurs chemins."""
    try:
        import matplotlib
        matplotlib.use("Agg")  # pas de fenêtre : on écrit dans un fichier
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib absent : figures non générées.")
        return []
    DOSSIER.mkdir(exist_ok=True)
    return [tracer_frontieres(plt), tracer_activations(plt), tracer_erreurs(plt)]


def tracer_frontieres(plt):
    """La frontière apprise pour ET, OU, NON-ET et XOR (une droite chacune)."""
    portes = charger_portes()
    fig, axes = plt.subplots(1, len(portes), figsize=(16, 4.4))
    n = 121
    grille = [-0.5 + 2 * i / (n - 1) for i in range(n)]
    for ax, (nom, cibles) in zip(axes, portes.items()):
        res = entrainer_perceptron(table_liste(cibles), epoques=20)
        (w1, w2), b = res["poids"], res["biais"]
        # Zones colorées : ce que le neurone répond en chaque point du plan.
        zone = [[marche(w1 * x + w2 * y + b) for x in grille] for y in grille]
        ax.contourf(grille, grille, zone, levels=[-0.5, 0.5, 1.5],
                    colors=["#f6d5d5", "#d5f3dc"])
        if w2 != 0:
            ax.plot(grille, [-(w1 * x + b) / w2 for x in grille], "k-", lw=2)
        elif w1 != 0:
            ax.axvline(-b / w1, color="k", lw=2)
        for (x1, x2), c in zip(ENTREES, cibles):
            ax.scatter(x1, x2, s=240, c="tab:green" if c else "tab:red",
                       edgecolors="k", zorder=3)
        statut = "appris" if res["appris"] else "échec"
        ax.set_title(f"{nom} : {statut}\nw=({w1}, {w2})  b={b}")
        ax.set_xlim(-0.5, 1.5)
        ax.set_ylim(-0.5, 1.5)
        ax.set_aspect("equal")
        ax.set_xlabel("x1")
        ax.set_ylabel("x2")
    fig.suptitle("Un neurone seul trace une droite : impossible de séparer le XOR")
    fig.tight_layout()
    chemin = DOSSIER / "frontieres.png"
    fig.savefig(chemin, dpi=110)
    plt.close(fig)
    return chemin


def tracer_activations(plt):
    """Interrupteur, variateur et rampe : seuil, sigmoïde, ReLU."""
    zs = [-4 + 8 * i / 400 for i in range(401)]
    fonctions = [("Seuil (Rosenblatt)", seuil), ("Sigmoïde", sigmoide), ("ReLU", relu)]
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.8))
    for ax, (nom, f) in zip(axes, fonctions):
        ax.plot(zs, [f(z) for z in zs], lw=2.5)
        ax.axhline(0, color="grey", lw=0.8)
        ax.axvline(0, color="grey", lw=0.8)
        ax.set_title(nom)
        ax.set_xlabel("z = somme pondérée + biais")
        ax.grid(alpha=0.3)
    fig.tight_layout()
    chemin = DOSSIER / "activations.png"
    fig.savefig(chemin, dpi=110)
    plt.close(fig)
    return chemin


def tracer_erreurs(plt):
    """Erreurs par époque : le ET tombe à zéro, le XOR ne descend jamais."""
    portes = charger_portes()
    fig, ax = plt.subplots(figsize=(7, 4))
    for nom, style in (("ET", "o-"), ("XOR", "s--")):
        res = entrainer_perceptron(table_liste(portes[nom]), epoques=20,
                                   arret_si_parfait=False)
        ax.plot(range(1, 21), res["erreurs"], style, label=nom)
    ax.set_xlabel("époque")
    ax.set_ylabel("erreurs (sur 4 exemples)")
    ax.set_title("Le perceptron converge sur le ET, tourne en rond sur le XOR")
    ax.set_xticks(range(1, 21, 2))
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    chemin = DOSSIER / "erreurs.png"
    fig.savefig(chemin, dpi=110)
    plt.close(fig)
    return chemin
