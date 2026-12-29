# الدرس 4: if والـ loops في بايثون: اعمل لعبة تخمين الرقم
# الفيديو: https://www.youtube.com/watch?v=cZI_48bSPJY

# if و else
age = 20
if age >= 18:
    print("تقدر تطلع رخصة")
else:
    print("استنى شوية")

# elif
score = 75
if score >= 85:
    print("امتياز")
elif score >= 65:
    print("جيد جدا")
else:
    print("محتاج تذاكر")

# for
for i in range(1, 6):
    print(i)

# while
n = 3
while n > 0:
    print(n)
    n -= 1
print("انطلق!")

# لعبة تخمين الرقم
import random

secret = random.randint(1, 100)
tries = 0
while True:
    guess = int(input("خمّن رقم من 1 لـ 100: "))
    tries += 1
    if guess > secret:
        print("أصغر من كده")
    elif guess < secret:
        print("أكبر من كده")
    else:
        print(f"برافو! عرفته في {tries} محاولات")
        break
