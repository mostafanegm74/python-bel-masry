# الدرس 17: الـ Classes في بايثون: اعمل حساب بنكي
# الفيديو: https://www.youtube.com/watch?v=Zo0AE3JFV0U

# الـ Class كاملة
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("اتحط", amount, "- الرصيد", self.balance)

    def withdraw(self, amount):
        if amount > self.balance:
            print("الرصيد مش مكفي")
        else:
            self.balance -= amount
            print("اتسحب", amount, "- الرصيد", self.balance)

# التجربة
ali = Account("Ali", 1000)
print(ali.owner, ali.balance)

ali.deposit(500)
ali.withdraw(2000)
ali.withdraw(300)

mona = Account("Mona")
mona.deposit(200)
print(ali.balance, mona.balance)
