# Exemple 11 — Trouvé nulle part : AttributeError
# Erreur attendue : AttributeError: 'Joueur' object has no attribute 'niveau'

class Joueur:
    jeu = "Donjon"

alice = Joueur()
print(alice.jeu)
print(alice.niveau)
