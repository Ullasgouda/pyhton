# . Aarav opens a basic bank account. Later, he upgrades to a savings account, and
# finally to a premium savings account with extra perks.
# Inheritance Chain: BankAccount → SavingsAccount → PremiumSavingsAccount
# Class Method: Count how many accounts have been created across all levels.
# Static Method: Validate if an interest rate is between 0–10%.
# Question: Write classes to simulate this hierarchy. Each time an account is created,
# the class method should increment the counter. Test the static method by passing valid
# and invalid interest rates.
class bankaccount:
    countt = 0

    def __init__(self, name):
        self.name = name
        bankaccount.count()

    @classmethod
    def count(clc):
        bankaccount.countt += 1

    def display(self):
        print(f"the no of bank account r created are : {bankaccount.countt}")

    @staticmethod
    def validation(rate):
        if rate > 0 and rate < 10:
            print("Valid intrest ")
        else:
            print("invalid intrest ")


class savingsaccount(bankaccount):
    def __init__(self, name,):
        super().__init__(name)


class supersavingsaccount(savingsaccount):
    def __init__(self, name):
        super().__init__(name)


obj1 = supersavingsaccount("ullas")
obj2 = savingsaccount("ullas")
obj2.display()
