# الدرس 25: نضّف الداتا بـ Pandas: التكرار والخانات الفاضية والكلام المتلخبط
# الفيديو: https://www.youtube.com/watch?v=uS42H8r57yU

# لو عايز تعمل نفس الداتا التجريبية
rows = """name,city,price
 Ahmed ,cairo,"1,200"
Mona,Giza,800
Mona,Giza,800
Ali,CAIRO,
Sara,alex,950
Omar,Giza,"1,100"
"""
open("orders.csv", "w", encoding="utf-8").write(rows)

# الكود كامل
import pandas as pd

df = pd.read_csv("orders.csv")
print(df)

print(df.isna().sum())

print(len(df))
df = df.drop_duplicates()
print(len(df))

df["name"] = df["name"].str.strip()
df["city"] = df["city"].str.title()
print(df["city"].unique().tolist())

df["price"] = df["price"].str.replace(",", "").astype(float)
df["price"] = df["price"].fillna(df["price"].median())
print(df)
