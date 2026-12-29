# الدرس 8: أول موديل Machine Learning ليك بـ Scikit-learn
# الفيديو: https://www.youtube.com/watch?v=QqBlFyX0cvU

# الكود كامل
from sklearn.datasets import load_iris

X, y = load_iris(return_X_y=True)
print(X.shape)

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)
print(len(X_train), len(X_test))

from sklearn.tree import DecisionTreeClassifier

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

from sklearn.metrics import accuracy_score

pred = model.predict(X_test)
print("الدقة:", accuracy_score(y_test, pred))

names = load_iris().target_names
print(names[model.predict([[5.1, 3.5, 1.4, 0.2]])[0]])
print(names[model.predict([[6.7, 3.0, 5.2, 2.3]])[0]])
