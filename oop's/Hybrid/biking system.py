# Program 4: Banking System
# Create:
# - Account
# - SavingsAccount
# - CurrentAccount
# - PremiumAccount
# Implement the required inheritance structure and display account details.
class account:
    def __init__(self, name, accountnumber):
        self.name = name
        self.accountnumber = accountnumber

    def display(self):
        return f"Name : {self.name}\nAccount Number : {self.accountnumber}"


class savingaccount(account):
    def __init__(self, name, accountnumber, intrest_rate):
        account.__init__(self, name, accountnumber)
        self.intrest_rate = intrest_rate

    def display(self):
        print(account.display(self), "Interst rate : ", self.intrest_rate)


class currentacciunt(account):
    def __init__(self, name, accountnumber, mentanece_charge):
        account.__init__(self, name, accountnumber)
        self.mentanence_charge = mentanece_charge

    def display(self):
        print(account.display(self), "Mentanece charges : ",
              self.mentanence_charge)


class premiumaccount(savingaccount, currentacciunt):
    def __init__(self, name, accountnumber, intrest_rate, mentanece_charge):
        savingaccount.__init__(self, name, accountnumber, intrest_rate)
        currentacciunt.__init__(self, name, accountnumber, mentanece_charge)

    def display(self):
        savingaccount.display(self)
        currentacciunt.display(self)


obj1 = premiumaccount("ullas", "2000002123456", "10%", 2000)
obj1.display()
