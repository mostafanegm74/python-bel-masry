# الدرس 5: الدوال في بايثون: اعمل آلة حاسبة بنفسك
# الفيديو: https://www.youtube.com/watch?v=B6yFsfY2hv4

# أول دالة
def greet(name):
    print(f"أهلا يا {name}")

greet("مصطفى")
greet("سارة")

# return
def add(a, b):
    return a + b

result = add(3, 4)
print(result)
print(add(10, 20))

# قيمة افتراضية
def power(x, n=2):
    return x ** n

print(power(5))
print(power(2, 10))

# الآلة الحاسبة
def calc(a, op, b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "مينفعش تقسم على صفر"
        return a / b
    return "عملية مش معروفة"

a = float(input("الرقم الأول: "))
op = input("العملية (+ - * /): ")
b = float(input("الرقم التاني: "))
print("النتيجة:", calc(a, op, b))
