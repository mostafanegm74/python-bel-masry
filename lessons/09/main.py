# الدرس 9: اعرف العميل اللي هيسيبك قبل ما يمشي: مشروع Churn بـ Python
# الفيديو: https://www.youtube.com/watch?v=kFX0xqiZutM

# لو عايز تعمل نفس الداتا التجريبية
import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score
rng = np.random.default_rng(0)
n = 2000
df = pd.DataFrame({
    "months": rng.integers(1, 73, n),
    "monthly_bill": rng.uniform(100, 600, n).round(),
    "monthly_contract": rng.integers(0, 2, n),
    "complaints": rng.poisson(1, n),
})
z = -1.5 - 0.04*df.months + 0.004*df.monthly_bill + 1.2*df.monthly_contract + 0.5*df.complaints
df["churn"] = (rng.random(n) < 1/(1+np.exp(-z))).astype(int)
df.to_csv("customers.csv", index=False)

# الكود كامل
import pandas as pd

df = pd.read_csv("customers.csv")
print(df.head(3))
print(df.churn.mean().round(2))

from sklearn.model_selection import train_test_split

X = df.drop(columns="churn")
y = df["churn"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score

model = RandomForestClassifier(
    n_estimators=200, max_depth=5, random_state=42)
model.fit(X_train, y_train)
prob = model.predict_proba(X_test)[:, 1]
print("ROC-AUC:", round(roc_auc_score(y_test, prob), 3))

imp = pd.Series(model.feature_importances_, index=X.columns)
print(imp.sort_values(ascending=False).round(2))

new = pd.DataFrame([[3, 550, 1, 3]], columns=X.columns)
print("احتمال إنه يمشي:", round(model.predict_proba(new)[0, 1], 2))
