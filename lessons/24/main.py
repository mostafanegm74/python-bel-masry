# الدرس 24: JSON في بايثون: اقرا وعدّل واحفظ داتا الـ APIs
# الفيديو: https://www.youtube.com/watch?v=1u-NAxEO06U

# الكود كامل
import json

text = '{"name": "Mona", "age": 25, "skills": ["Python", "SQL"]}'
data = json.loads(text)
print(data["name"], data["skills"][0])

data["age"] += 1
data["skills"].append("Pandas")
print(json.dumps(data, indent=2))

with open("user.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False)
with open("user.json", encoding="utf-8") as f:
    back = json.load(f)
print(back == data)

weather = '{"city": "Cairo", "days": [{"day": "Sat", "temp": 22},'\
          '{"day": "Sun", "temp": 24}, {"day": "Mon", "temp": 19}]}'
w = json.loads(weather)
for d in w["days"]:
    print(d["day"], d["temp"])
temps = [d["temp"] for d in w["days"]]
print("Average:", round(sum(temps) / len(temps), 1))
