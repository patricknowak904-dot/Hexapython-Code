# Exemple 24 — Les catégories aussi s'apprennent sur le train
# Sortie attendue :
# Train seul : ['C', 'Q', 'S']
# Test seul : ['C', 'S']
# S -> [0, 0, 1]
# C -> [1, 0, 0]
# None -> [0, 0, 0]

train = ["S", "C", "Q", "S"]
test = ["S", "C", None]

print("Train seul :", sorted(set(train)))
print("Test seul :", sorted({p for p in test if p}))

cats = sorted(set(train))

def one_hot(port):
    return [1 if port == c else 0 for c in cats]

for p in test:
    print(p, "->", one_hot(p))
