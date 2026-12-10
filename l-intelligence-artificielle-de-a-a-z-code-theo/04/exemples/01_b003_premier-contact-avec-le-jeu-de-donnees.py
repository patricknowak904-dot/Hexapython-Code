# Exemple 1 — Premier contact avec le jeu de données

import pandas as pd

df = pd.read_csv('titanic.csv')
print(df.shape)
df.head()
df.info()
df.isna().sum()
df.describe()
