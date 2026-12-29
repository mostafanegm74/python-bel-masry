# الدرس 20: حلّل آراء العملاء بـ Machine Learning (Sentiment Analysis)
# الفيديو: https://www.youtube.com/watch?v=T301g9IvOug

# الكود كامل
import pandas as pd

df = pd.read_csv("reviews.csv")
print(df.shape)
print(df["label"].value_counts())

from sklearn.feature_extraction.text import TfidfVectorizer

vec = TfidfVectorizer()
X = vec.fit_transform(df["text"])
print(X.shape)

from sklearn.linear_model import LogisticRegression

model = LogisticRegression().fit(X, df["label"])

tests = ["الأكل حلو والتوصيل سريع",
         "الطلب اتأخر ووصل بارد",
         "السعر غالي بس الطعم ممتاز"]
for t, p in zip(tests, model.predict(vec.transform(tests))):
    label = "إيجابي" if p == 1 else "سلبي"
    print(label, "-", t)

probs = model.predict_proba(vec.transform(tests))[:, 1]
print(probs.round(2))

# ملف reviews.csv اللي في الفيديو
# text,label
# الأكل جميل جدا والخدمة سريعة,1
# الطلب وصل سخن وطعمه حلو,1
# المكان نضيف والناس محترمة,1
# أحلى بيتزا أكلتها,1
# السعر حلو والكمية كبيرة,1
# التوصيل سريع والأكل ممتاز,1
# تجربة جميلة وهكرر تاني,1
# الموظفين ذوق جدا,1
# الطعم ممتاز والتغليف حلو,1
# بجد حاجة تحفة,1
# الأكل طازة ونضيف,1
# خدمة ممتازة وأسعار كويسة,1
# الشاورما حلوة جدا,1
# وصل في معاده والأكل جميل,1
# أنصح بيه جدا,1
# الحلويات تحفة والسعر مناسب,1
# المطعم هادي وجميل,1
# الأكل حلو والتعامل محترم,1
# مبسوط جدا من الطلب,1
# كل حاجة كانت ممتازة,1
# الأكل وصل بارد ووحش,0
# التوصيل اتأخر ساعة,0
# الطعم وحش ومش نضيف,0
# الخدمة بطيئة جدا,0
# السعر غالي والكمية قليلة,0
# الطلب وصل ناقص,0
# مش هطلب منهم تاني,0
# الموظف كان قليل الذوق,0
# البيتزا كانت محروقة,0
# الأكل بايت وريحته وحشة,0
# أسوأ تجربة في حياتي,0
# التغليف بايظ والأكل وقع,0
# استنيت كتير ومحدش رد,0
# الفراخ نيّة من جوه,0
# المكان زحمة ومش نضيف,0
# مش أنصح بيه خالص,0
# الطعم عادي والسعر غالي,0
# اتأخر جدا والأكل بارد,0
# الحساب غلط وزودوا علينا,0
# خدمة وحشة جدا,0
