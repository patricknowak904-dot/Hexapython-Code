"""Étape 4 (blocs b017 à b021) : transformer le texte en nombres sans mentir au modèle."""

from collections import Counter

from donnees import sous_titre, titre

TITRES_FREQUENTS = ('Mr', 'Mrs', 'Miss', 'Master')


def one_hot(valeur, categories):
    """Rangée d'interrupteurs : un 1 dans la case de la valeur, des 0 partout ailleurs.

    Une valeur inconnue (ou None) donne une rangée de zéros.
    """
    return [1 if valeur == c else 0 for c in categories]


def extraire_titre(nom):
    """'Braund, Mr. Owen Harris' → 'Mr'."""
    if ',' not in nom or '.' not in nom:
        return 'Inconnu'
    return nom.split(',', 1)[1].split('.', 1)[0].strip()


def regrouper_titre(titre_civil):
    """Garde les titres fréquents et regroupe les rares (Dr, Rev, Col...)."""
    return titre_civil if titre_civil in TITRES_FREQUENTS else 'Rare'


def demo_numerotation():
    """b018 : numéroter les ports invente un ordre, et la moyenne invente un port."""
    ports = ["S", "C", "Q", "S", "C"]
    codes = {"C": 0, "Q": 1, "S": 2}
    nums = [codes[p] for p in ports]
    print(nums)
    moyenne = sum(nums) / len(nums)
    print(moyenne)


def demo_one_hot():
    """b019 : l'encodage one-hot, une rangée d'interrupteurs."""
    ports = ["S", "C", "Q", "S"]
    categories = sorted(set(ports))
    print(categories)
    for p in ports:
        ligne = [1 if p == c else 0 for c in categories]
        print(p, ligne)


def demo_dummies_pur(passagers):
    """b020 en Python pur : le sexe en 0/1 et le port en one-hot, avec drop_first."""
    ports = sorted({p['embarked'] for p in passagers if p['embarked']})
    gardees = ports[1:]  # drop_first : la 1re colonne se déduit des autres
    print('Colonnes :', ['Sex'] + [f'Embarked_{c}' for c in gardees])
    for p in passagers[:3]:
        ligne = [int(p['sex'] == 'female')] + one_hot(p['embarked'], gardees)
        print(ligne, '←', p['sex'], p['embarked'])


def demo_pandas_dummies(passagers):
    """b020 avec pandas, si pandas est installé."""
    try:
        import pandas as pd
    except ImportError:
        print('pandas absent : voici la même chose en Python pur.')
        return
    df = pd.DataFrame(passagers).rename(columns=str.capitalize)
    df["Sex"] = df["Sex"].map({"male": 0, "female": 1})
    df = pd.get_dummies(df, columns=["Embarked"],
                        drop_first=True, dtype=int)
    print(df.filter(like="Embarked").head(3))


def demo_cardinalite(passagers):
    """b021 : ne pas tout passer au one-hot ; extraire le titre du nom."""
    n = len(passagers)
    billets = len({p['ticket'] for p in passagers})
    print(f'Billets distincts : {billets} pour {n} passagers → {billets} colonnes en one-hot !')
    exemple = 'Braund, Mr. Owen Harris'
    print(f'Titre extrait de {exemple!r} : {extraire_titre(exemple)}')
    titres = Counter(regrouper_titre(extraire_titre(p['name'])) for p in passagers)
    for t, nb in titres.most_common():
        groupe = [p for p in passagers if regrouper_titre(extraire_titre(p['name'])) == t]
        taux = 100 * sum(p['survived'] for p in groupe) / nb
        print(f'  {t:7}: {nb:4} passagers, {taux:5.1f} % de survie')


def lancer(passagers):
    titre('ÉTAPE 4 - Encoder les catégories (b017 à b021)')
    sous_titre('b017 · Trois ports, trois interrupteurs')
    print("ports = ['C', 'Q', 'S']  (Cherbourg, Queenstown, Southampton)")
    sous_titre('b018 · Le mensonge de la numérotation')
    demo_numerotation()
    print('Moyenne = 1.0 = Queenstown... alors que personne n\u2019y a embarqué !')
    sous_titre('b019 · L\u2019encodage one-hot')
    demo_one_hot()
    sous_titre('b020 · get_dummies et drop_first')
    demo_pandas_dummies(passagers)
    demo_dummies_pur(passagers)
    sous_titre('b021 · Trop de catégories : billets et noms')
    demo_cardinalite(passagers)
