# Exemple 4 — Un diagnostic automatique en deux règles
# Sortie attendue :
# rigide     -> sous-apprentissage
# par coeur  -> sur-apprentissage
# équilibré  -> bon ajustement

def diagnostic(train, valid):
    t, v = train[-1], valid[-1]
    if t > 0.3:
        return "sous-apprentissage"
    if v - t > 0.2:
        return "sur-apprentissage"
    return "bon ajustement"

courbes = {
    "rigide": ([0.9, 0.7, 0.6], [0.95, 0.74, 0.65]),
    "par coeur": ([0.9, 0.1, 0.02], [0.95, 0.5, 0.7]),
    "équilibré": ([0.9, 0.3, 0.15], [0.95, 0.35, 0.22]),
}
for nom, (train, valid) in courbes.items():
    print(f"{nom:10} -> {diagnostic(train, valid)}")
