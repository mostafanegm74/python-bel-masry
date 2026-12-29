# الدرس 22: NumPy للمبتدئين: حسابات كتير في سطر واحد
# الفيديو: https://www.youtube.com/watch?v=EKPgPQfOUEU

# الكود كامل
import numpy as np

grades = np.array([70, 85, 90, 60, 95])
print(grades + 5)
print(grades.mean())
print(grades.max(), grades.min())

print(grades[grades >= 80])

scores = np.array([[70, 80],
                   [90, 85],
                   [60, 75]])
print(scores.shape)
print(scores.mean(axis=0).round(1))
print(scores.mean(axis=1))

print(np.arange(1, 13).reshape(3, 4))
