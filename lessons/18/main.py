# الدرس 18: Matplotlib للمبتدئين: ارسم مبيعات المحل
# الفيديو: https://www.youtube.com/watch?v=H7McMBAlZVA

# الكود كامل
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")
df["total"] = df["qty"] * df["price"]

by_product = df.groupby("product")["total"].sum().sort_values()
by_product.plot(kind="barh", color="teal")
plt.title("Sales by product")
plt.show()

df["month"] = pd.to_datetime(df["date"]).dt.month
monthly = df.pivot_table(index="month", columns="product",
                         values="total", aggfunc="sum")
monthly.plot(marker="o")
plt.title("Monthly sales by product")
plt.xticks([1, 2, 3])
plt.show()

df.groupby("city")["total"].sum().plot(kind="pie", autopct="%1.0f%%")
plt.ylabel("")
plt.savefig("cities.png", dpi=150)

# ملف sales.csv هو نفس ملف فيديو Pandas، والكود اللي بيعمله موجود في وصف فيديو Pandas.
