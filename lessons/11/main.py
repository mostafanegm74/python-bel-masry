# الدرس 11: اللستات في بايثون: اعمل قايمة مهام بنفسك
# الفيديو: https://www.youtube.com/watch?v=QNG6z4-o-Z8

# اللستات
tasks = ["أذاكر بايثون", "أشتري عيش", "أكلم ماما"]
print(tasks)
print(tasks[0])
print(tasks[-1])

# append و remove
tasks.append("أروح الجيم")
tasks.remove("أشتري عيش")
print(tasks)
print(len(tasks))

# enumerate
for i, t in enumerate(tasks, start=1):
    print(i, t)

# دوال جاهزة
nums = [5, 3, 9, 1]
print(sorted(nums))
print(max(nums), min(nums), sum(nums))
print("أكلم ماما" in tasks)

# برنامج قايمة المهام
tasks = []
while True:
    cmd = input("add / done / show / exit: ")
    if cmd == "add":
        tasks.append(input("المهمة: "))
    elif cmd == "done":
        n = int(input("رقم المهمة: "))
        print("خلصت:", tasks.pop(n - 1))
    elif cmd == "show":
        for i, t in enumerate(tasks, start=1):
            print(i, t)
    elif cmd == "exit":
        break
