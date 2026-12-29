# الدرس 23: قاعدة بيانات في بايثون: SQLite و SQL للمبتدئين
# الفيديو: https://www.youtube.com/watch?v=SunMPRfchzo

# الكود كامل
import sqlite3

con = sqlite3.connect("shop.db")
cur = con.cursor()
cur.execute("""CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT, city TEXT, total REAL)""")

rows = [("Ahmed", "Cairo", 1200), ("Mona", "Giza", 800),
        ("Ali", "Cairo", 450), ("Sara", "Alex", 950)]
cur.executemany("INSERT INTO customers (name, city, total) "
                "VALUES (?, ?, ?)", rows)
con.commit()

cur.execute("SELECT name, total FROM customers "
            "WHERE city = 'Cairo'")
print(cur.fetchall())

cur.execute("""SELECT city, SUM(total) FROM customers
               GROUP BY city ORDER BY 2 DESC""")
print(cur.fetchall())

import pandas as pd

print(pd.read_sql("SELECT * FROM customers", con))

# لو شغّلت الكود تاني، امسح ملف shop.db الأول عشان الجدول ميتعملش مرتين.
