# Exemple 1 — Un modèle qui apprend par cœur
# Sortie attendue :
# Entraînement : 100 %
# Test : 50 %

# Un modèle qui apprend par cœur
train = {12: "pair", 7: "impair", 30: "pair",
         15: "impair", 8: "pair", 21: "impair"}
test = {4: "pair", 9: "impair", 16: "pair",
        33: "impair"}

def predire(x):
    return train.get(x, "pair")

def score(donnees):
    bons = 0
    for x, y in donnees.items():
        if predire(x) == y:
            bons += 1
    return 100 * bons // len(donnees)

print("Entraînement :", score(train), "%")
print("Test :", score(test), "%")
