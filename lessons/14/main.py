# الدرس 14: Pandas للمبتدئين: حلّل مبيعات محل في دقايق
# الفيديو: https://www.youtube.com/watch?v=QQRURvEV5z8

# لو عايز تعمل نفس الداتا التجريبية
import numpy as np, pandas as pd
rng = np.random.default_rng(7)
n = 600
products = {"Coffee": 45, "Tea": 20, "Juice": 35, "Cake": 60}
p = rng.choice(list(products), n, p=[0.4, 0.25, 0.2, 0.15])
df = pd.DataFrame({
    "date": pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 90, n), unit="D"),
    "product": p,
    "city": rng.choice(["Cairo", "Giza", "Alex"], n, p=[0.45, 0.35, 0.2]),
    "qty": rng.integers(1, 5, n),
})
df["price"] = df["product"].map(products)
df.sort_values("date").to_csv("sales.csv", index=False)

# الكود كامل
import pandas as pd

df = pd.read_csv("sales.csv")
print(df.shape)
print(df.head())

df["total"] = df["qty"] * df["price"]
print(df["total"].sum())

print(df.groupby("product")["total"].sum().sort_values(ascending=False))

cairo = df[df["city"] == "Cairo"]
print(len(cairo), cairo["total"].mean().round(1))

df["date"] = pd.to_datetime(df["date"])
monthly = df.groupby(df["date"].dt.month)["total"].sum()
print(monthly)
