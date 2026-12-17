# Épisode 6 : Le Neurone Artificiel (Perceptron)

Coder un perceptron de zéro, comprendre le rôle des poids, du biais et de la fonction d'activation, faire le lien avec la régression logistique et démontrer pourquoi un seul neurone échoue sur le XOR.

## Ce que tu apprends

- Perceptron de Rosenblatt
- Poids et biais
- Fonctions d'activation (seuil, sigmoïde, ReLU)
- Séparabilité linéaire
- Problème du XOR

## Le projet

Projet compagnon de l'épisode 6 d'HexaPython : on code un perceptron de zéro, avec la somme pondérée, le biais et les activations seuil, sigmoïde et ReLU. On le relie à la régression logistique, puis on démontre par le code, par une boucle détectée et par l'algèbre qu'un neurone seul ne peut pas apprendre le XOR. Le banc d'essai des portes logiques, le défi majorité/parité, le comptage des fonctions apprenables et les figures des frontières de décision sont inclus.

## Contenu du dossier

- `projet/` : le programme complet de l'épisode, avec sa sortie dans `projet/sortie-attendue.txt`
- `exemples/` : un fichier par exemple montré dans la vidéo, avec la sortie attendue en commentaire
- `defis/` : les défis proposés dans l'épisode

## Lancer le projet

Python 3.11 ou plus récent est recommandé.

```bash
pip install -r requirements.txt
cd projet
python main.py
```
