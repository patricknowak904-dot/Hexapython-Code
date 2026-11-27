"""Partie 5 : matrice de confusion, précision, rappel, F1 (blocs b031 à b040)."""
from outils import f1, matrice_confusion, titre


def compte(reel, pred, r0, p0):
    """Nombre d'e-mails dont l'étiquette réelle vaut r0 et la prédiction p0."""
    return sum(1 for r, p in zip(reel, pred) if r == r0 and p == p0)


def demo_matrice():
    titre("b031 / b032 - La matrice de confusion sur dix e-mails")
    reel = [1, 1, 1, 0, 0, 0, 0, 1, 0, 0]
    predit = [1, 0, 1, 0, 1, 0, 0, 1, 0, 0]
    vp, fp, fn, vn = matrice_confusion(reel, predit)
    print("VP =", vp, "| FN =", fn)
    print("FP =", fp, "| VN =", vn)
    print(f"exactitude : {(vp + vn) / len(reel):.0%}")


def demo_modele_paresseux():
    titre("b033 / b034 - L'exactitude qui ment : 1 % de spams")
    reel = [1] * 10 + [0] * 990
    predit = [0] * 1000  # répond toujours « normal »
    bons = sum(r == p for r, p in zip(reel, predit))
    attrapes = sum(r and p for r, p in zip(reel, predit))
    print(f"Exactitude : {bons / len(reel):.0%}")
    print("Spams attrapés :", attrapes, "sur", sum(reel))


def demo_precision_rappel():
    titre("b036 - Précision et rappel")
    vp, fp, fn = 12, 3, 8
    precision = vp / (vp + fp)
    rappel = vp / (vp + fn)
    print(f"Précision : {precision:.2f}")
    print(f"Rappel    : {rappel:.2f}")
    print("Modèle paresseux : rappel = 0 / (0 + 10) = 0.00, démasqué.")


def demo_f1():
    titre("b038 - Le F1, moyenne harmonique")
    cas = [("équilibré", 0.80, 0.60), ("extrême", 1.00, 0.02)]
    for nom, p, r in cas:
        moyenne = (p + r) / 2
        print(f"{nom:<10} moyenne={moyenne:.2f}", f" F1={f1(p, r):.2f}")


def demo_seuils():
    titre("b039 - Le seuil fait pencher la balance")
    probas = [0.95, 0.85, 0.70, 0.60, 0.45,
              0.40, 0.30, 0.20, 0.10, 0.05]
    reel = [1, 1, 0, 1, 1, 0, 1, 0, 0, 0]
    for seuil in (0.3, 0.5, 0.8):
        pred = [1 if p >= seuil else 0 for p in probas]
        vp = compte(reel, pred, 1, 1)
        fp = compte(reel, pred, 0, 1)
        fn = compte(reel, pred, 1, 0)
        prec = vp / (vp + fp)
        rap = vp / (vp + fn)
        print(f"seuil {seuil} : précision {prec:.2f},", f"rappel {rap:.2f}")


def lancer():
    demo_matrice()
    demo_modele_paresseux()
    demo_precision_rappel()
    demo_f1()
    demo_seuils()
