# Exemple 15 — Le seul effet technique du tiret bas simple
# Sortie attendue :
# 2
# False

import sys
import types

banque = types.ModuleType("banque")
exec("taux = 2\n_secret = 42", banque.__dict__)
sys.modules["banque"] = banque

from banque import *

print(taux)
print("_secret" in globals())
