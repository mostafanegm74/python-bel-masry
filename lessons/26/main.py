# الدرس 26: قسّم عملاءك تلقائي بـ K-Means (Clustering)
# الفيديو: https://www.youtube.com/watch?v=as1--1jfypw

# لو عايز تعمل نفس الداتا التجريبية
import numpy as np, pandas as pd
rng = np.random.default_rng(7)
groups = [(1500, 2, 60), (6000, 8, 50), (12000, 4, 40)]
rows = []
for spend, visits, n in groups:
    rows.append(pd.DataFrame({"spend": rng.normal(spend, spend * 0.15, n).round(),
                              "visits": rng.normal(visits, 1.2, n).clip(1).round()}))
pd.concat(rows).sample(frac=1, random_state=1).to_csv("customers.csv", index=False)

# الكود كامل
import pandas as pd

df = pd.read_csv("customers.csv")
print(df.shape)
print(df.head(3))

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

X = StandardScaler().fit_transform(df[["spend", "visits"]])
km = KMeans(n_clusters=3, n_init=10, random_state=42)
df["group"] = km.fit_predict(X)

print(df.groupby("group")[["spend", "visits"]].mean().round())
print(df["group"].value_counts().sort_index())

import matplotlib.pyplot as plt

plt.scatter(df["spend"], df["visits"], c=df["group"])
plt.xlabel("spend"); plt.ylabel("visits")
plt.title("Customer groups")
plt.savefig("groups.png")
