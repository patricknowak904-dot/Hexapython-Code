# Épisode 1 : Tout est objet : ce que Python fait vraiment quand tu écris class

Expliquer précisément ce qu'est une classe, une instance et un espace de noms, et prédire où Python va chercher un attribut.

## Ce que tu apprends

- tout est objet
- __dict__ et espaces de noms
- attributs de classe vs d'instance
- type() et isinstance()
- résolution d'attributs

## Le projet

Ce projet reprend, chapitre par chapitre, l'épisode 1 de la saison POO d'HexaPython : « Tout est objet ». Il exécute tous les exemples de la vidéo, de l'épée fantôme partagée entre les joueurs au défi final. On y voit les espaces de noms (__dict__), les attributs de classe et d'instance, type() et isinstance(), ainsi que la résolution d'attributs. Un petit outil « détective » (origine et chemin_de_recherche) indique où Python trouve chaque attribut. Lancez simplement `python main.py`.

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
