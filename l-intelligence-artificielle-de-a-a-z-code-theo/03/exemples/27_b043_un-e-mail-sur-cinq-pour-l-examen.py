# Exemple 27 — Un e-mail sur cinq pour l'examen
# Sortie attendue :
# entraînement : 3680
# test : 921
# spams dans le test : 363
# part de spam : 0.394
# part globale : 0.394

n, n_spam = 4601, 1813
etiquettes = [1] * n_spam + [0] * (n - n_spam)
test = [i for i in range(n) if i % 5 == 0]
train = [i for i in range(n) if i % 5 != 0]
spam_test = sum(etiquettes[i] for i in test)
print("entraînement :", len(train))
print("test :", len(test))
print("spams dans le test :", spam_test)
print("part de spam :", round(spam_test / len(test), 3))
print("part globale :", round(n_spam / n, 3))
