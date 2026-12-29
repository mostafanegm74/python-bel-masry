# الدرس 1: تعلم بايثون من الصفر: أول برنامج ليك من غير ما تسطّب حاجة
# الفيديو: https://www.youtube.com/watch?v=RO9X63jhsFA

name = input("اسمك إيه؟ ")
birth_year = int(input("اتولدت سنة كام؟ "))
age = 2026 - birth_year
days = age * 365
print(f"يا {name}، عمرك تقريبا {age} سنة")
print(f"يعني عشت حوالي {days} يوم!")
