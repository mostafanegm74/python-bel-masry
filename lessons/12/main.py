# الدرس 12: الـ Dictionary في بايثون: اعمل لعبة أسئلة
# الفيديو: https://www.youtube.com/watch?v=ALrfMwmy3TI

# Dictionary
student = {"name": "سارة", "age": 22, "track": "AI"}
print(student["name"])
print(student.get("city", "مش موجود"))

# إضافة وتعديل
student["city"] = "الجيزة"
student["age"] = 23
print(student)

# items
for key, value in student.items():
    print(key, ":", value)

# منيو كافيه
prices = {"قهوة": 45, "شاي": 20, "كرواسون": 35}
order = ["قهوة", "كرواسون", "شاي"]
total = sum(prices[x] for x in order)
print("الحساب:", total)

# لعبة الأسئلة
questions = {
    "عاصمة مصر؟": "القاهرة",
    "2 ** 3 = ؟": "8",
    "مين عمل بايثون؟": "جيدو",
}
score = 0
for q, ans in questions.items():
    if input(q + " ").strip() == ans:
        print("صح!")
        score += 1
    else:
        print("غلط، الإجابة:", ans)
print(f"نتيجتك {score} من {len(questions)}")
