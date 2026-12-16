# Bank Account Management
# Create a class BankAccount
# Requirements:
# -Create instance variables: account_holder, balance.
# -Create an instance method deposit() to add money.
# -Create an instance method display_balance() to display the balance.
# - Create a class variable bank_name.
# - Create a class method change_bank_name() to change the bank name,
class BankAccount:
    bank_name = "SBI"

    def bank(selef, account_holder, balance):
        selef.account_holder = account_holder
        selef.balance = balance
        print(
            f"{selef.account_holder} , your are having {selef.balance} RS balance in your account")

    def deposit(selef, deposit_amount):
        selef.deposit_amount = deposit_amount
        selef.balance += selef.deposit_amount
        print(f"{selef.balance} is your current balence after deposit")

    def display_balance(selef):
        print(f"Name:{selef.account_holder}\nBalance:{selef.balance}")

    @classmethod
    def change_bank_name(cls, bank_name):
        cls.bank_name = bank_name
        print(f"Bank_Name:{cls.bank_name}")


obj1 = BankAccount()
obj1.b_name = input("Enter the bank name : ")
obj1.name = input("Enter your name: ")
obj1.bank(obj1.name, 20000)
obj1.depo = int(input("Enter the ammount u want to deposit : "))
obj1.deposit(obj1.depo)
obj1.display_balance()
BankAccount().change_bank_name(obj1.b_name)
