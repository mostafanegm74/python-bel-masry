# الدرس 19: توقّع سعر الشقة بـ Machine Learning (Linear Regression)
# الفيديو: https://www.youtube.com/watch?v=w_HVHJnSjso

# لو عايز تعمل نفس الداتا التجريبية
import numpy as np, pandas as pd
rng = np.random.default_rng(3)
n = 300
area = rng.integers(70, 221, n)
rooms = np.clip((area // 45) + rng.integers(-1, 2, n), 1, 5)
floor = rng.integers(0, 11, n)
price = area * 22000 + rooms * 60000 - floor * 15000 + rng.normal(0, 150000, n)
df = pd.DataFrame({"area": area, "rooms": rooms, "floor": floor,
                   "price": (price // 1000 * 1000).astype(int)})
df.to_csv("flats.csv", index=False)

# الكود كامل
import pandas as pd

df = pd.read_csv("flats.csv")
print(df.shape)
print(df.head())

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

X = df[["area", "rooms", "floor"]]
y = df["price"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)

from sklearn.metrics import r2_score, mean_absolute_error

pred = model.predict(X_test)
print(round(r2_score(y_test, pred), 3))
print(round(mean_absolute_error(y_test, pred)))

for name, c in zip(X.columns, model.coef_):
    print(name, round(c))

new = pd.DataFrame({"area": [120], "rooms": [3], "floor": [2]})
print(round(model.predict(new)[0]))
