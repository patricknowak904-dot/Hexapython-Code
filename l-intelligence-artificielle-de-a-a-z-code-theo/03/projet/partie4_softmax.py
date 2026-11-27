"""Partie 4 : softmax et tri en trois dossiers (blocs b021 à b030)."""
import math

from outils import sigmoide, softmax, softmax_naive, titre

CLASSES = ["perso", "promo", "spam"]

# (part de mots commerciaux, part de mots suspects) et dossier attendu
X_TRI = [(0.0, 0.0), (0.2, 0.1), (1.0, 0.0),
         (0.9, 0.2), (0.0, 1.0), (0.1, 0.9)]
Y_TRI = [0, 0, 1, 1, 2, 2]


def perte_multi(probas, vraie_classe):
    """Entropie croisée multi-classe : moins le log de la part du bon dossier."""
    return -math.log(probas[vraie_classe])


def scores_tri(W, b, x):
    """Un score linéaire par dossier, chacun avec ses propres poids."""
    return [W[k][0] * x[0] + W[k][1] * x[1] + b[k] for k in range(len(CLASSES))]


def entrainer_trieur(epoques=1000, taux=0.5):
    """Descente de gradient : softmax, erreur p - y (one-hot), correction."""
    W = [[0.0, 0.0] for _ in CLASSES]
    b = [0.0 for _ in CLASSES]
    n = len(X_TRI)
    for _ in range(epoques):
        gW = [[0.0, 0.0] for _ in CLASSES]
        gb = [0.0 for _ in CLASSES]
        for x, y in zip(X_TRI, Y_TRI):
            p = softmax(scores_tri(W, b, x))
            for k in range(len(CLASSES)):
                err = p[k] - (1 if k == y else 0)
                gW[k][0] += err * x[0] / n
                gW[k][1] += err * x[1] / n
                gb[k] += err / n
        for k in range(len(CLASSES)):
            W[k][0] -= taux * gW[k][0]
            W[k][1] -= taux * gW[k][1]
            b[k] -= taux * gb[k]
    return W, b


def predire_dossier(W, b, x):
    """Argmax : le dossier qui reçoit la plus grosse part de la pizza."""
    p = softmax(scores_tri(W, b, x))
    return CLASSES[p.index(max(p))], p


def demo_softmax():
    titre("b022 - La softmax : exponentielle, puis division par le total")
    probas = softmax_naive([2.0, 1.0, 0.1])
    for d, p in zip(CLASSES, probas):
        print(f"{d:6s} {p:.3f}")
    print(f"total  {sum(probas):.3f}")


def demo_debordement():
    titre("b023 - Le piège : exp(1000) déborde")
    try:
        print(softmax_naive([1000, 999, 998]))
    except OverflowError as erreur:
        print("OverflowError :", erreur)


def demo_softmax_stable():
    titre("b024 - La parade : on retire le plus grand score")
    for scores in ([2, 1, 0], [1000, 999, 998]):
        probas = softmax(scores)
        print([f"{p:.3f}" for p in probas])


def demo_sigmoide_cas_particulier():
    titre("b025 - La sigmoïde est une softmax à deux dossiers")
    print(f"sigmoïde       : {sigmoide(1.5):.4f}")
    print(f"softmax [z, 0] : {softmax([1.5, 0])[0]:.4f}")


def demo_perte_multi():
    titre("b026 / b027 - Entropie croisée multi-classe")
    vrai = CLASSES.index("spam")
    modele_a = [0.1, 0.2, 0.7]
    modele_b = [0.6, 0.3, 0.1]
    print(f"modèle A : {perte_multi(modele_a, vrai):.3f}")
    print(f"modèle B : {perte_multi(modele_b, vrai):.3f}")


def demo_gradient_multi():
    titre("b028 - Le gradient reste p - y, en version liste (one-hot)")
    p = softmax([2.0, 1.0, 0.1])
    y = [0, 0, 1]
    gradient = [pk - yk for pk, yk in zip(p, y)]
    print([f"{g:.3f}" for g in gradient])


def demo_trieur():
    titre("b029 - Trieur à trois dossiers : perso, promo, spam")
    W, b = entrainer_trieur()
    ok = sum(predire_dossier(W, b, x)[0] == CLASSES[y] for x, y in zip(X_TRI, Y_TRI))
    print("bien classés :", ok, "/", len(X_TRI))
    for x in [(0.8, 0.1), (0.05, 0.05), (0.2, 0.8)]:
        dossier, p = predire_dossier(W, b, x)
        parts = " ".join(f"{c}={v:.2f}" for c, v in zip(CLASSES, p))
        print(x, "->", dossier, f"  ({parts})")
    print("b030 - Six sans-faute ne prouvent rien : il faut mesurer les erreurs.")


def lancer():
    demo_softmax()
    demo_debordement()
    demo_softmax_stable()
    demo_sigmoide_cas_particulier()
    demo_perte_multi()
    demo_gradient_multi()
    demo_trieur()
