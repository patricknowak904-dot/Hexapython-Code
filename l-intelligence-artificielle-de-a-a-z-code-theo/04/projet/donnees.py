"""Données de l'épisode 4 et petits utilitaires d'affichage.

Le vrai fichier du Titanic n'est pas fourni avec le projet. On travaille donc sur deux sources :
- un extrait de huit vraies lignes, celui montré dans la vidéo ;
- un jeu SYNTHÉTIQUE de 891 passagers, généré de façon déterministe.
  Il imite la structure du vrai : mêmes colonnes, mêmes nombres de trous,
  342 survivants, 681 billets distincts, 15 billets gratuits
  et trois suites à 512,33 livres.
Les chiffres du vrai fichier cités dans la vidéo sont rangés dans REFERENCE_VRAI.
"""

import math
import random

# Huit vraies lignes du Titanic, collées dans une chaîne de texte (bloc b004)
EXTRAIT_CSV = '''survived,pclass,sex,age,fare,embarked
0,3,male,22,7.25,S
1,1,female,38,71.28,C
1,3,female,26,7.92,S
0,3,male,,8.46,Q
1,2,male,,13.0,S
1,1,female,38,80.0,
1,1,female,35,512.33,C
0,3,male,2,21.08,S'''

# Chiffres du vrai fichier (891 passagers), tels qu'annoncés dans la vidéo
REFERENCE_VRAI = {
    'passagers': 891,
    'age_manquants': 177,
    'cabine_manquantes': 687,
    'port_manquants': 2,
    'lignes_completes': 183,
    'avec_age': 714,
    'mediane_age': 28,
    'mediane_tarif': 14.45,
    'moyenne_tarif': 32.2,
    'max_tarif': 512.33,
    'survivants': 342,
    'billets_distincts': 681,
    'tarifs_nuls': 15,
}

NB_PASSAGERS = 891
NB_SURVIVANTS = 342
NB_AGES_MANQUANTS = 177
NB_CABINES_CONNUES = 891 - 687
NB_BILLETS_PARTAGES = 891 - 681
NB_TARIFS_NULS = 15

# Paramètres du générateur, choisis pour ressembler au vrai navire
REPARTITION_CLASSES = {1: 216, 2: 184, 3: 491}
PROBA_FEMME = {1: 94 / 216, 2: 76 / 184, 3: 144 / 491}
AGE_CLASSE = {1: (38, 14), 2: (30, 13), 3: (25, 11)}       # (moyenne, écart-type)
TARIF_CLASSE = {1: (4.1, 0.55), 2: (2.75, 0.4), 3: (2.1, 0.3)}  # sur le log du tarif
PORTS_CLASSE = {
    1: (('C', 0.40), ('Q', 0.01), ('S', 0.59)),
    2: (('C', 0.09), ('Q', 0.02), ('S', 0.89)),
    3: (('C', 0.13), ('Q', 0.15), ('S', 0.72)),
}
BONUS_CLASSE = {1: 1.1, 2: 0.3, 3: -0.9}
LETTRES_CABINE = {1: 'ABCDE', 2: 'DEF', 3: 'EFG'}
NOMS = ['Smith', 'Brown', 'Johnson', 'Williams', 'Taylor', 'Andersson', 'Kelly',
        'Murphy', 'Sage', 'Goodwin', 'Carter', 'Allison', 'Fortune', 'Harris',
        'Palsson', 'Rice', 'Skoog', 'Panula', 'Davies', 'Thomas']
PRENOMS_H = ['John', 'William', 'James', 'George', 'Charles', 'Thomas', 'Henry', 'Edward']
PRENOMS_F = ['Mary', 'Anna', 'Elizabeth', 'Margaret', 'Helen', 'Alice', 'Ellen', 'Bertha']


def titre(texte):
    """Affiche un grand titre de partie."""
    print()
    print('=' * 72)
    print(texte)
    print('=' * 72)


def sous_titre(texte):
    """Affiche un sous-titre de bloc."""
    print()
    print(f'--- {texte} ---')


def _choisir_port(rng, pclass):
    """Tire un port d'embarquement selon la classe (Cherbourg : surtout la 1re classe)."""
    tirage = rng.random()
    cumul = 0.0
    for port, proba in PORTS_CLASSE[pclass]:
        cumul += proba
        if tirage < cumul:
            return port
    return 'S'


def _top_indices(scores, k):
    """Indices des k plus grands scores, départagés par l'indice (déterministe)."""
    ordre = sorted(range(len(scores)), key=lambda i: (-scores[i], i))
    return set(ordre[:k])


def _tirer_titre(rng, femme, age):
    """Titre de civilité, comme dans les vrais noms : Mr, Mrs, Miss, Master..."""
    if femme:
        return 'Miss' if age < 18 or rng.random() < 0.35 else 'Mrs'
    if age < 13:
        return 'Master'  # le titre des jeunes garçons
    if rng.random() < 0.03:
        return rng.choice(['Dr', 'Rev', 'Col'])
    return 'Mr'


def _ajouter_tarifs_extremes(rng, passagers):
    """Trois suites de luxe à 512,33 livres et quinze billets à zéro, comme dans le vrai fichier."""
    premieres = [p for p in passagers if p['pclass'] == 1]
    for p in premieres[:3]:
        p['fare'] = 512.33
    candidats = [p for p in passagers if p['fare'] != 512.33]
    for p in rng.sample(candidats, NB_TARIFS_NULS):
        p['fare'] = 0.0


def _tirer_survie(rng, passagers):
    """Survie tirée d'un score latent : femmes, enfants et 1re classe d'abord.

    On garde exactement les 342 meilleurs scores, comme les 342 vrais survivants.
    """
    scores = []
    for p in passagers:
        logit = -1.4 + BONUS_CLASSE[p['pclass']]
        if p['sex'] == 'female':
            logit += 2.6
        if p['age'] < 13:
            logit += 1.5
        elif p['age'] >= 60:
            logit -= 0.8
        if p['embarked'] == 'C':
            logit += 0.3
        logit += 0.1 * math.log1p(p['fare'])
        u = min(max(rng.random(), 1e-9), 1 - 1e-9)
        scores.append(logit + math.log(u / (1 - u)))  # bruit logistique
    for i in _top_indices(scores, NB_SURVIVANTS):
        passagers[i]['survived'] = 1


def _partager_billets(rng, passagers):
    """210 passagers partagent le billet d'un autre passager de leur classe.

    On obtient ainsi 891 - 210 = 681 billets distincts.
    """
    partagent = set(rng.sample(range(len(passagers)), NB_BILLETS_PARTAGES))
    proprietaires = {
        c: [p for i, p in enumerate(passagers) if i not in partagent and p['pclass'] == c]
        for c in (1, 2, 3)
    }
    for i in sorted(partagent):
        p = passagers[i]
        p['ticket'] = rng.choice(proprietaires[p['pclass']])['ticket']


def _creuser_trous(rng, passagers):
    """Crée les trous du vrai fichier, et ces trous ne tombent pas au hasard.

    - 177 âges manquent, surtout en 3e classe ;
    - seules 204 cabines sont connues, surtout en 1re classe ;
    - 2 ports d'embarquement manquent, chez deux passagères de 1re classe.
    """
    bonus_age = {1: 0.0, 2: 0.05, 3: 0.35}
    scores = [rng.random() + bonus_age[p['pclass']] for p in passagers]
    for i in _top_indices(scores, NB_AGES_MANQUANTS):
        passagers[i]['age'] = None
    bonus_cabine = {1: 1.6, 2: 0.25, 3: 0.0}
    scores = [rng.random() + bonus_cabine[p['pclass']] for p in passagers]
    for i in _top_indices(scores, NB_CABINES_CONNUES):
        p = passagers[i]
        p['cabin'] = rng.choice(LETTRES_CABINE[p['pclass']]) + str(rng.randint(2, 128))
    femmes_1re = [p for p in passagers if p['pclass'] == 1 and p['sex'] == 'female']
    for p in femmes_1re[:2]:
        p['embarked'] = None


def generer_titanic(graine=42):
    """Génère 891 passagers façon Titanic, toujours les mêmes pour une graine donnée.

    Chaque passager est un dictionnaire avec les clés suivantes :
    id, survived, pclass, name, sex, age, ticket, fare, cabin, embarked.
    Une case vide vaut None, l'équivalent du NaN de pandas.
    """
    rng = random.Random(graine)
    classes = [c for c, n in REPARTITION_CLASSES.items() for _ in range(n)]
    rng.shuffle(classes)
    codes = rng.sample(range(100000, 1000000), NB_PASSAGERS)
    passagers = []
    for i, pclass in enumerate(classes):
        femme = rng.random() < PROBA_FEMME[pclass]
        if rng.random() < 0.09:
            age = rng.uniform(0.4, 12.0)  # les enfants
        else:
            mu, sd = AGE_CLASSE[pclass]
            age = min(80.0, max(15.0, rng.gauss(mu, sd)))
        age = 0.42 if age < 1 else float(round(age))
        titre_civil = _tirer_titre(rng, femme, age)
        prenom = rng.choice(PRENOMS_F if femme else PRENOMS_H)
        mu_t, sd_t = TARIF_CLASSE[pclass]
        passagers.append({
            'id': i + 1,
            'survived': 0,
            'pclass': pclass,
            'name': f'{rng.choice(NOMS)}, {titre_civil}. {prenom}',
            'sex': 'female' if femme else 'male',
            'age': age,
            'ticket': str(codes[i]),
            'fare': round(math.exp(rng.gauss(mu_t, sd_t)), 2),
            'cabin': None,
            'embarked': _choisir_port(rng, pclass),
        })
    _ajouter_tarifs_extremes(rng, passagers)
    _tirer_survie(rng, passagers)
    _partager_billets(rng, passagers)
    _creuser_trous(rng, passagers)
    return passagers
