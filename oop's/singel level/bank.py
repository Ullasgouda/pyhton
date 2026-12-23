# 1.	A bank wants to manage customer accounts. The base Account class stores account number and balance with
# deposit/withdraw methods.A SavingsAccount subclass adds an interest rate.
# Question: Write a program to deposit money into a savings account and then calculate interest earned after 1 year.

class bank:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balancee = balance

    def account_no(self):
        print(f"{self.account_number} is your acoount number ")

    def balence(self):
        print(f"your balence is {self.balancee}")

    def dep(self, amount):
        self.amount = amount
        self.balancee = self.balancee
        print(f"your balence after deposit is {self.balancee}")

    def witdror(self, amount1):
        self.amount1 = amount1
        self.balancee = self.balancee
        print(f"your balence after witdraw is {self.balancee}")


class savingsaccount(bank):

    def dep(self, amount):
        self.amount = amount
        if amount is not None:
            self.balancee += self.amount
            print(f"your balence after deposit is {self.balancee}")
        else:
            super().dep(amount)

    def witdror(self, amount1):
        self.amount1 = amount1
        if amount1 is not None:
            self.balancee -= self.amount1
            print(f"your balence after withdraw is {self.balancee}")
        else:
            super().dep(amount1)

    def cal_intrest(self, intrest, year):
        self.year = year
        self.intrest = intrest
        self.intrest = (self.balancee*(self.intrest/100))*self.year
        self.balancee += self.intrest
        print(
            f"your intrest is {self.intrest} and your balence is {self.balancee}")


account_number = int(input("Account number: "))
balence = int(input("Balence: "))
obj1 = savingsaccount(account_number, balence)
obj1.account_no()
obj1.balence()
obj1.dep(None)
obj1.dep(1000)
obj1.witdror(200)
obj1.cal_intrest(2, 1)
