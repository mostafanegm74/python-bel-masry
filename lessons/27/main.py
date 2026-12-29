# الدرس 27: Decision Tree: موديل بيشرحلك قرّر إزاي
# الفيديو: https://www.youtube.com/watch?v=DWogTk_8QJw

# لو عايز تعمل نفس الداتا التجريبية
import numpy as np, pandas as pd
rng = np.random.default_rng(5)
n = 400
minutes = rng.integers(1, 31, n)
visits = rng.integers(1, 11, n)
cart = rng.integers(0, 2, n)
score = minutes * 0.15 + visits * 0.3 + cart * 2.5 + rng.normal(0, 1, n)
buy = (score > 5).astype(int)
pd.DataFrame({"minutes": minutes, "visits": visits, "cart": cart, "buy": buy}).to_csv("visitors.csv", index=False)

# الكود كامل
import pandas as pd

df = pd.read_csv("visitors.csv")
print(df.shape)
print(df["buy"].mean().round(2))

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X = df[["minutes", "visits", "cart"]]
y = df["buy"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=0)
tree = DecisionTreeClassifier(max_depth=2, random_state=0)
tree.fit(X_train, y_train)
print(round(tree.score(X_test, y_test), 2))

from sklearn.tree import export_text
print(export_text(tree, feature_names=list(X.columns)))

for name, imp in zip(X.columns, tree.feature_importances_):
    print(name, round(imp, 2))

new = pd.DataFrame({"minutes": [12], "visits": [3], "cart": [1]})
print(tree.predict(new)[0], tree.predict_proba(new)[0].round(2))
