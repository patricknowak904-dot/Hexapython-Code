# Épisode 4 : Préparation des données (Data Preprocessing)

Nettoyer un jeu de données réel avec pandas : traiter les valeurs manquantes et aberrantes, encoder les catégories, normaliser ou standardiser, découper en train, validation et test sans fuite de données, puis mesurer l'impact sur l'entraînement.

## Ce que tu apprends

- Valeurs manquantes et aberrantes
- Encodage one-hot
- Normalisation et standardisation
- Découpage train / validation / test
- Fuite de données (data leakage)

## Le projet

Projet Python de l'épisode 4 d'HexaPython : préparer un jeu de données façon Titanic avant l'entraînement. Le programme rejoue chaque exemple de la vidéo : valeurs manquantes et aberrantes, one-hot, min-max, score z, découpage stratifié et fuite de données. Il construit ensuite un barème fit/transform et mesure l'effet de chaque étape sur une régression logistique codée en Python pur. Tout tourne avec la bibliothèque standard. pandas est optionnel.

## Contenu du dossier

- `projet/` : le programme complet de l'épisode, avec sa sortie dans `projet/sortie-attendue.txt`
- `exemples/` : un fichier par exemple montré dans la vidéo, avec la sortie attendue en commentaire
- `defis/` : les défis proposés dans l'épisode

## Lancer le projet

Python 3.11 ou plus récent est recommandé.

```bash
cd projet
python main.py
```
