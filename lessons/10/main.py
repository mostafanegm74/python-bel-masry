# الدرس 10: اعمل شات بوت بسيط بـ Python يرد على أسئلة العملاء
# الفيديو: https://www.youtube.com/watch?v=9wTRADnHXRM

# الكود كامل
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

data = [
    ("مواعيد العمل إيه، فاتحين امتى", "إحنا فاتحين من 9 الصبح لـ 10 بالليل"),
    ("التوصيل بكام، الشحن بكام", "التوصيل بـ 30 جنيه لأي مكان في القاهرة"),
    ("ازاي ارجع المنتج، عايز ارجع حاجة", "تقدر ترجعه خلال 14 يوم ومعاك الفاتورة"),
    ("بتقبلوا فيزا، الدفع ازاي", "أيوه، بنقبل فيزا وكاش وفودافون كاش"),
]
questions = [q for q, a in data]
vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4))
X = vec.fit_transform(questions)

def reply(msg):
    scores = cosine_similarity(vec.transform([msg]), X)[0]
    best = scores.argmax()
    if scores[best] < 0.3:
        return "مش فاهم سؤالك، ممكن توضّح؟"
    return data[best][1]

while True:
    msg = input("إنت: ")
    if msg == "خروج":
        break
    print("البوت:", reply(msg))
