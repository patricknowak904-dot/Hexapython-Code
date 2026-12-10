# Exemple 10 — Numéroter les ports : la fausse bonne idée
# Sortie attendue :
# [2, 0, 1, 2, 0]
# 1.0

ports = ["S", "C", "Q", "S", "C"]
codes = {"C": 0, "Q": 1, "S": 2}
nums = [codes[p] for p in ports]
print(nums)
moyenne = sum(nums) / len(nums)
print(moyenne)
