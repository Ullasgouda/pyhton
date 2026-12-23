# syntax:^_~
# class a:
#     def __init__(self):

#     def method_name(self):
# class b(a):
#     def __init__(self):

#     def method_name(self):
# class c(b):

#     def __init__(self):

#     def method_name(self):
# obj1=b(a)#i can get the acces the class a and class b only
# obj1=c(b)#i ca get the method of the class b valu and class c class a also
# Multilevel inheritance example: payment methods

# class Payment:
#     def __init__(self, amount):
#         self.amount = amount

#     def pay(self):
#         print(f"Processing payment of ${self.amount:.2f}")


# class CardPayment(Payment):
#     def __init__(self, amount, card_number):
#         super().__init__(amount)
#         self.card_number = card_number

#     def pay(self):
#         super().pay()
#         print(f"Paid using card ending in {self.card_number[-4:]}")


# class CreditCardPayment(CardPayment):
#     def __init__(self, amount, card_number, credit_limit):
#         super().__init__(amount, card_number)
#         self.credit_limit = credit_limit

#     def pay(self):
#         if self.amount > self.credit_limit:
#             print("Payment declined: credit limit exceeded")
#             return
#         super().pay()
#         print(
#             f"Credit card payment successful. Remaining limit: ${self.credit_limit - self.amount:.2f}")


# class DebitCardPayment(CardPayment):
#     def __init__(self, amount, card_number, balance):
#         super().__init__(amount, card_number)
#         self.balance = balance

#     def pay(self):
#         if self.amount > self.balance:
#             print("Payment declined: insufficient balance")
#             return
#         super().pay()
#         print(
#             f"Debit card payment successful. Remaining balance: ${self.balance - self.amount:.2f}")


# credit = CreditCardPayment(250.00, "1234567812345678", 1000.00)
# credit.pay()


# debit = DebitCardPayment(500.00, "8765432187654321", 300.00)
# debit.pay()
class grand_father:
    def __init__(self, gfname, gfwealth):
        self.gfname = gfname
        self.gfwealth = gfwealth

    def display(self):
        return f"The Grandfather name is {self.gfname} and he madw wealth around {self.gfwealth}lak"


class father(grand_father):
    def __init__(self, gfname, gfwealth, fname, fwealth):
        super().__init__(gfname, gfwealth)
        self.fname = fname
        self.fwealth = fwealth

    def display(self):
        return super().display()+"\n"+f"the father name is {self.fname} and the wealth he done is {self.fwealth}lak"


class son(father):
    def __init__(self, gfname, gfwealth, fname, fwealth, snmae, swealthe):
        super().__init__(gfname, gfwealth, fname, fwealth)
        self.snmae = snmae
        self.swealthe = swealthe

    def display(self):
        return super().display()+"\n"+f"The son name is {self.snmae} and the wealt is{self.swealthe}lak"


obj1 = son("karibasapaa", 3000000, "virupakshagouda", 100000000,
           "ullasgoudavpatil", 2000000000000000000000)
print(obj1.display())
