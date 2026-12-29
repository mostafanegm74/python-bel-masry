# الدرس 13: الملفات و CSV في بايثون: اعمل متتبع مصاريف
# الفيديو: https://www.youtube.com/watch?v=2kU5WKIbM-M

# الكتابة في ملف
# with open("notes.txt", "w", encoding="utf-8") as f:
#     f.write("أول سطر\n")
#     f.write("تاني سطر\n")

# القراية
with open("notes.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())

# الإضافة
with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("سطر جديد\n")
print(open("notes.txt", encoding="utf-8").read())

# متتبع المصاريف
import csv

rows = [
    ["date", "item", "amount"],
    ["12-01", "مواصلات", 60],
    ["12-01", "أكل", 150],
    ["12-02", "نت", 250],
    ["12-03", "أكل", 90],
]
with open("expenses.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)

total = 0
by_item = {}
with open("expenses.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        amount = float(row["amount"])
        total += amount
        by_item[row["item"]] = by_item.get(row["item"], 0) + amount
print("إجمالي المصاريف:", total)
print(by_item)

# ملف expenses.csv اللي في الفيديو
# date,item,amount
# 12-01,مواصلات,60
# 12-01,أكل,150
# 12-02,نت,250
# 12-03,أكل,90
