# Épisode 3 : Régression Logistique & Classification

Transformer une régression en classifieur grâce à la sigmoïde, l'entraîner avec l'entropie croisée, l'étendre au multi-classe avec la softmax et l'évaluer avec la matrice de confusion, la précision, le rappel et le F1 sur un vrai détecteur de spam.

## Ce que tu apprends

- Fonction sigmoïde
- Entropie croisée
- Frontière de décision
- Matrice de confusion, précision, rappel, F1
- Softmax multi-classe

## Le projet

Projet de l'épisode 3 de la saison « L'Intelligence Artificielle de A à Z » : on transforme une régression en classifieur avec la sigmoïde, on l'entraîne avec l'entropie croisée, puis on l'étend au multi-classe avec la softmax. Les exemples de la vidéo sont repris bloc par bloc : matrice de confusion, précision, rappel, F1 et réglage du seuil. Un détecteur de spam est entraîné sur une copie synthétique et déterministe du jeu Spambase, car le programme tourne sans réseau. Les graphiques sont enregistrés dans le dossier sorties/.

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
