# Exemple 12 — Le one-hot en une ligne avec pandas

import pandas as pd

df = pd.read_csv("titanic.csv")
df["Sex"] = df["Sex"].map({"male": 0, "female": 1})
df = pd.get_dummies(df, columns=["Embarked"],
                    drop_first=True, dtype=int)
print(df.filter(like="Embarked").head(3))
