# Exemple 31 — Seuil 0,5 contre seuil 0,8
# Sortie attendue :
# seuil 0.5 : P 94.0%  R 95.0%  F1 94.5%  vrais e-mails bloqués 22
# seuil 0.8 : P 98.2%  R 88.2%  F1 92.9%  vrais e-mails bloqués 6

# seuil : (vp, fn, fp, vn) sur les 921 e-mails de test
resultats = {
    0.5: (345, 18, 22, 536),
    0.8: (320, 43, 6, 552),
}
for seuil, (vp, fn, fp, vn) in resultats.items():
    p = vp / (vp + fp)
    r = vp / (vp + fn)
    f1 = 2 * p * r / (p + r)
    print(f"seuil {seuil} : P {p:.1%}  R {r:.1%}  "
          f"F1 {f1:.1%}  vrais e-mails bloqués {fp}")
