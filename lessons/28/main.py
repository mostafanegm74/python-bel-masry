# الدرس 28: Random Forest: ليه شجر كتير أحسن من شجرة واحدة
# الفيديو: https://www.youtube.com/watch?v=MOhx0-CfhxU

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
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("visitors.csv")
X = df[["minutes", "visits", "cart"]]
y = df["buy"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=0)
tree = DecisionTreeClassifier(random_state=0).fit(X_train, y_train)
print(round(tree.score(X_test, y_test), 2))

from sklearn.ensemble import RandomForestClassifier

forest = RandomForestClassifier(n_estimators=100,
                                max_depth=4, random_state=0)
forest.fit(X_train, y_train)
print(round(forest.score(X_test, y_test), 2))
print(len(forest.estimators_))

for name, imp in zip(X.columns, forest.feature_importances_):
    print(name, round(imp, 2))

new = pd.DataFrame({"minutes": [12], "visits": [3], "cart": [1]})
print(forest.predict(new)[0], forest.predict_proba(new)[0].round(2))
