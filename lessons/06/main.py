# الدرس 6: 5 مشاريع بايثون للمبتدئين تحطها في الـ CV
# الفيديو: https://www.youtube.com/watch?v=iUdBimqfy64

# مولّد كلمات السر
import random, string

chars = string.ascii_letters + string.digits + "!@#$%"
password = "".join(random.choice(chars) for _ in range(12))
print(password)
