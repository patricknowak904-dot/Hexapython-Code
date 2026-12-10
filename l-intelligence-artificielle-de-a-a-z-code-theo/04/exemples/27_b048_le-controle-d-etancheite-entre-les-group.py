# Exemple 27 — Le contrôle d'étanchéité entre les groupes
# Sortie attendue :
# train-valid : [13]
# train-test : [21]
# valid-test : []

train_ids = [1, 2, 3, 5, 8, 13, 21, 34]
valid_ids = [4, 6, 9, 13]
test_ids = [7, 10, 21, 40]

def overlap(a, b):
    return sorted(set(a) & set(b))

print("train-valid :", overlap(train_ids, valid_ids))
print("train-test :", overlap(train_ids, test_ids))
print("valid-test :", overlap(valid_ids, test_ids))
