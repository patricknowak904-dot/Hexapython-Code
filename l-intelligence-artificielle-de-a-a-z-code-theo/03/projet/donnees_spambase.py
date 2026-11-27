"""Copie synthétique du jeu Spambase (UCI, Hewlett-Packard, 1999).

Le vrai fichier n'est pas téléchargé, car le programme doit tourner sans réseau.
On fabrique donc, avec une graine fixe, un tableau de même structure :
- 4601 e-mails, dont 1813 spams rangés EN PREMIER (comme le vrai fichier) ;
- 48 fréquences de mots (en %), 6 fréquences de caractères et 3 mesures
  sur les suites de majuscules (moyenne, plus longue, total).
Quelques e-mails « ambigus » mélangent les deux profils, pour que le
problème ne soit pas trivial (comme dans la vraie vie).
"""
import numpy as np

N_EMAILS = 4601
N_SPAMS = 1813
PART_AMBIGUE = 0.07

MOTS = ["make", "address", "all", "3d", "our", "over", "remove", "internet",
        "order", "mail", "receive", "will", "people", "report", "addresses",
        "free", "business", "email", "you", "credit", "your", "font", "000",
        "money", "hp", "hpl", "george", "650", "lab", "labs", "telnet", "857",
        "data", "415", "85", "technology", "1999", "parts", "pm", "direct",
        "cs", "meeting", "original", "project", "re", "edu", "table",
        "conference"]
CARACTERES = [";", "(", "[", "!", "$", "#"]
MAJUSCULES = ["maj_moyenne", "maj_plus_longue", "maj_total"]
NOMS_MESURES = MOTS + CARACTERES + MAJUSCULES

# Penchant de chaque mesure : positif = typique du spam, négatif = du courrier
# normal (de George, chez HP !), absent = neutre.
PENCHANT = {
    "free": 2, "money": 2, "remove": 2, "000": 2, "$": 2, "!": 2,
    "your": 1.5, "business": 1, "credit": 1, "our": 1, "you": 1,
    "receive": 1, "order": 1, "over": 1, "internet": 1, "addresses": 1,
    "font": 1, "email": 0.5, "mail": 0.5, "all": 0.5, "make": 0.5,
    "people": 0.5, "3d": 0.5, "report": 0.5, "address": 0.5, "will": 0.3,
    "#": 0.3,
    "george": -3, "hp": -2.5, "hpl": -2.5, "meeting": -2, "650": -1.5,
    "re": -1.5, "edu": -1.5, "lab": -1, "labs": -1, "telnet": -1,
    "857": -1, "data": -1, "415": -1, "85": -1, "1999": -1, "pm": -1,
    "cs": -1, "original": -1, "project": -1, "conference": -1,
    "technology": -0.5, ";": -0.5, "(": -0.5, "parts": -0.3,
    "direct": -0.3, "table": -0.3, "[": -0.3,
}

# Suites de majuscules : (médiane spam, médiane normal, dispersion log-normale)
PARAMS_MAJ = {
    "maj_moyenne": (2.5, 1.0, 0.5),
    "maj_plus_longue": (45.0, 10.0, 0.9),
    "maj_total": (250.0, 80.0, 0.9),
}


def _profils_frequences():
    """Probabilité de présence et fréquence moyenne, ligne 0 = normal, 1 = spam."""
    noms = MOTS + CARACTERES
    presence = np.full((2, len(noms)), 0.15)
    moyenne = np.full((2, len(noms)), 0.3)
    for j, nom in enumerate(noms):
        s = PENCHANT.get(nom, 0.0)
        if s == 0:
            continue
        favori = 1 if s > 0 else 0
        presence[favori, j] = 0.15 + 0.15 * abs(s)
        presence[1 - favori, j] = 0.15 / (1 + abs(s))
        moyenne[favori, j] = 0.3 * (1 + 0.3 * abs(s))
    return presence, moyenne


def generer_spambase(graine=2024):
    """Renvoie X (4601 x 57) et y (1 = spam), avec les spams en premier."""
    rng = np.random.default_rng(graine)
    y = np.array([1] * N_SPAMS + [0] * (N_EMAILS - N_SPAMS))
    d = len(NOMS_MESURES)

    # Profil de chaque mesure : celui de la vraie classe, sauf pour les
    # e-mails ambigus où chaque mesure tire son profil à pile ou face.
    ambigu = rng.random(N_EMAILS) < PART_AMBIGUE
    melange = (rng.random((N_EMAILS, d)) < 0.5).astype(int)
    profil = np.where(ambigu[:, None], melange, y[:, None])

    presence, moyenne = _profils_frequences()
    k = presence.shape[1]
    colonnes = np.arange(k)
    p_presence = presence[profil[:, :k], colonnes]
    m_valeur = moyenne[profil[:, :k], colonnes]
    present = rng.random((N_EMAILS, k)) < p_presence
    valeurs = rng.exponential(m_valeur)
    frequences = np.round(np.clip(np.where(present, valeurs, 0.0), 0.0, 20.0), 2)

    tirages = []
    for j, nom in enumerate(MAJUSCULES):
        med_spam, med_normal, sigma = PARAMS_MAJ[nom]
        mediane = np.where(profil[:, k + j] == 1, med_spam, med_normal)
        tirages.append(rng.lognormal(np.log(mediane), sigma))
    maj_moyenne = np.round(1 + tirages[0], 3)
    maj_plus_longue = np.round(1 + tirages[1])
    maj_total = np.round(maj_plus_longue + tirages[2])

    X = np.column_stack([frequences, maj_moyenne, maj_plus_longue, maj_total])
    return X, y
