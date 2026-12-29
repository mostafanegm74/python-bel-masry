# الدرس 16: الأخطاء في بايثون: try و except وإزاي برنامجك ميقعش
# الفيديو: https://www.youtube.com/watch?v=VgSfrzeMjEY

# لما البرنامج يقع
age = int(input("سنك كام؟ "))
print("السنة الجاية هتبقى", age + 1)

# try و except
try:
    age = int(input("سنك كام؟ "))
    print("السنة الجاية هتبقى", age + 1)
except ValueError:
    print("اكتب رقم لو سمحت")

# القسمة على صفر
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "مينفعش تقسم على صفر"

print(divide(10, 2))
print(divide(10, 0))

# نسأل لحد ما يكتب صح
while True:
    try:
        n = int(input("اكتب رقم: "))
        break
    except ValueError:
        print("ده مش رقم، جرّب تاني")
print("الرقم:", n)
