"""Étape 8 (blocs b037, b043, b044, b047) : le barème complet, appris puis appliqué."""

from statistics import mean, median, pstdev

from aberrantes import seuils_iqr
from donnees import sous_titre, titre
from encodage import extraire_titre, one_hot, regrouper_titre

# Les quatre niveaux de préparation comparés dans l'expérience finale
ETAPES = ('brut', 'imputation', 'encodage', 'standard')


class Bareme:
    """Préparation façon scikit-learn : fit() écrit le barème, transform() l'applique.

    Tout ce qui se calcule à partir des données est appris dans fit(), sur l'entraînement
    SEUL, puis figé : la médiane, les seuils des quartiles, les catégories du one-hot,
    les moyennes et les écarts-types.
    """

    def __init__(self, etape='standard'):
        if etape not in ETAPES:
            raise ValueError(f'étape inconnue : {etape}')
        self.etape = etape
        self.appris = False

    def fit(self, passagers):
        ages = [p['age'] for p in passagers if p['age'] is not None]
        tarifs = [p['fare'] for p in passagers]
        self.mediane_age = median(ages)
        self.seuil_bas, self.seuil_haut = seuils_iqr(tarifs)
        self.ports = sorted({p['embarked'] for p in passagers if p['embarked'] is not None})
        self.titres = sorted({regrouper_titre(extraire_titre(p['name'])) for p in passagers})
        ages_pleins = [self._age(p) for p in passagers]
        tarifs_prepares = [self._tarif(p) for p in passagers]
        self.moy_age, self.ecart_age = mean(ages_pleins), pstdev(ages_pleins)
        self.moy_tarif, self.ecart_tarif = mean(tarifs_prepares), pstdev(tarifs_prepares)
        self.ids_apprentissage = {p['id'] for p in passagers}
        self.appris = True
        return self

    def _age(self, p):
        return self.mediane_age if p['age'] is None else p['age']

    def _tarif(self, p):
        # Écrêtage au seuil haut des quartiles, seulement à l'étape finale
        if self.etape == 'standard':
            return min(p['fare'], self.seuil_haut)
        return p['fare']

    def transformer_un(self, p):
        """Transforme un passager en liste de nombres, sans rien recalculer."""
        if not self.appris:
            raise RuntimeError('Appelez fit() sur l\u2019entraînement avant transform().')
        if self.etape == 'brut':
            # Brut : seules les colonnes déjà numériques et sans trou sont utilisables
            return [float(p['pclass']), p['fare']]
        age, tarif = self._age(p), self._tarif(p)
        if self.etape == 'standard':
            age = (age - self.moy_age) / self.ecart_age
            tarif = (tarif - self.moy_tarif) / self.ecart_tarif
        x = [float(p['pclass']), age, float(p['age'] is None), tarif,
             float(p['cabin'] is not None)]
        if self.etape in ('encodage', 'standard'):
            x.append(float(p['sex'] == 'female'))
            x += one_hot(p['embarked'], self.ports)
            x += one_hot(regrouper_titre(extraire_titre(p['name'])), self.titres)
        return x

    def transform(self, passagers):
        return [self.transformer_un(p) for p in passagers]

    def noms_colonnes(self):
        if self.etape == 'brut':
            return ['pclass', 'fare']
        noms = ['pclass', 'age', 'age_manquant', 'fare', 'cabine_connue']
        if self.etape in ('encodage', 'standard'):
            noms += ['femme'] + [f'port_{c}' for c in self.ports]
            noms += [f'titre_{t}' for t in self.titres]
        return noms

    def resume(self):
        return [
            f'médiane de l\u2019âge      : {self.mediane_age}',
            f'seuils des quartiles  : tarif dans [{self.seuil_bas:.2f} ; {self.seuil_haut:.2f}]',
            f'catégories one-hot    : ports {self.ports}, titres {self.titres}',
            f'âge   moyenne / écart : {self.moy_age:.2f} / {self.ecart_age:.2f}',
            f'tarif moyenne / écart : {self.moy_tarif:.2f} / {self.ecart_tarif:.2f} (après écrêtage)',
            f'appris sur            : {len(self.ids_apprentissage)} passagers d\u2019entraînement',
        ]


def demo_one_hot_separe():
    """b043 : encoder train et test chacun de son côté fait perdre une colonne."""
    train = ["S", "C", "Q", "S"]
    test = ["S", "C", None]

    print("Train seul :", sorted(set(train)))
    print("Test seul :", sorted({p for p in test if p}))

    cats = sorted(set(train))

    def one_hot(port):
        return [1 if port == c else 0 for c in cats]

    for p in test:
        print(p, "->", one_hot(p))


def demo_squelette():
    """b047 : tout le squelette en Python pur."""
    train_age = [22, None, 38, 26, 35, None, 54, 2]
    train_port = ["S", "C", "C", "S", "Q", "S", "S", "C"]
    test_age = [None, 30]
    test_port = ["Q", "S"]

    # Le barème : appris sur l'entraînement seul
    known = [a for a in train_age if a is not None]
    med = median(known)
    filled = [med if a is None else a for a in train_age]
    mu = mean(filled)
    sigma = pstdev(filled)
    ports = sorted(set(train_port))

    # Le même barème, appliqué à n'importe qui
    def prepare(age, port):
        age = med if age is None else age
        z = round((age - mu) / sigma, 2)
        onehot = [int(port == p) for p in ports]
        return [z] + onehot

    print("barème :", med, round(mu, 2), round(sigma, 2))
    print("ports :", ports)
    for a, p in zip(test_age, test_port):
        print(prepare(a, p))


def lancer(train):
    titre('ÉTAPE 8 - Le barème complet (b037, b043, b044, b047)')
    sous_titre('b037 · L\u2019ordre qui compte')
    print('Découper (stratifié) → apprendre le barème sur train → appliquer tel quel à val et test.')
    sous_titre('b043 · Le bug du one-hot encodé séparément')
    demo_one_hot_separe()
    sous_titre('b044 · Tout ce qui s\u2019écrit dans le barème (appris sur train)')
    bareme = Bareme('standard').fit(train)
    for ligne in bareme.resume():
        print(ligne)
    print('Colonnes produites :', bareme.noms_colonnes())
    exemple = train[0]
    print('Exemple :', {k: exemple[k] for k in ('pclass', 'sex', 'age', 'fare', 'cabin', 'embarked')})
    print('  →', [round(x, 2) for x in bareme.transformer_un(exemple)])
    sous_titre('b047 · Le squelette complet en Python pur')
    demo_squelette()
    return bareme
