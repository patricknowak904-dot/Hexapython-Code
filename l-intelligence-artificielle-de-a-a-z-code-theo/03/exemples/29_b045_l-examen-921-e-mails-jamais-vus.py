# Exemple 29 — L'examen : 921 e-mails jamais vus
# Sortie attendue :
# e-mails de test : 921
# exactitude : 95.7%
# précision  : 94.0%
# rappel     : 95.0%
# F1         : 94.5%

vp, fn = 345, 18   # spams : attrapés / ratés
fp, vn = 22, 536   # normaux : bloqués / livrés

total = vp + fn + fp + vn
exactitude = (vp + vn) / total
precision = vp / (vp + fp)
rappel = vp / (vp + fn)
f1 = 2 * precision * rappel / (precision + rappel)

print("e-mails de test :", total)
print(f"exactitude : {exactitude:.1%}")
print(f"précision  : {precision:.1%}")
print(f"rappel     : {rappel:.1%}")
print(f"F1         : {f1:.1%}")
