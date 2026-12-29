# الدرس 15: حوّل موديل Machine Learning لـ API بـ FastAPI
# الفيديو: https://www.youtube.com/watch?v=SCmSoR3acas

# train.py
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
import joblib

X, y = load_iris(return_X_y=True)
model = DecisionTreeClassifier(random_state=42).fit(X, y)
joblib.dump(model, "model.joblib")
print("الموديل اتحفظ")

# app.py
from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI()
model = joblib.load("model.joblib")
names = ["setosa", "versicolor", "virginica"]

class Flower(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

@app.post("/predict")
def predict(f: Flower):
    x = [[f.sepal_length, f.sepal_width,
          f.petal_length, f.petal_width]]
    return {"species": names[model.predict(x)[0]]}

# أوامر الترمينال
# pip install fastapi uvicorn joblib scikit-learn
# uvicorn app:app

# بعدها افتح localhost:8000/docs في المتصفح وجرّب الـ API.
