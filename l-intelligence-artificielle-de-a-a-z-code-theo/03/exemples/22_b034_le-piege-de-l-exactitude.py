# Exemple 22 — Le piège de l'exactitude
# Sortie attendue :
# Exactitude : 99%
# Spams attrapés : 0 sur 10

reel = [1] * 10 + [0] * 990
predit = [0] * 1000  # répond toujours « normal »
bons = sum(r == p for r, p in zip(reel, predit))
attrapes = sum(r and p for r, p in zip(reel, predit))
print(f"Exactitude : {bons / len(reel):.0%}")
print("Spams attrapés :", attrapes, "sur", sum(reel))
