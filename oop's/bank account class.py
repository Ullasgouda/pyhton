class bank():
    def state(self, account_holder, balence):
        self.account_holder = account_holder
        self.balence = balence

    def display(self):
        deposit = int(input("Enter the amount to deposit: "))
        self.balence += deposit
        print("Account holder:", self.account_holder)
        print("Updated balance:", self.balence)


bank1 = bank()
bank1.account_holder = input("Enter your account holder name: ")
bank1.balence = int(input("Enter your account balance: "))
bank1.state(bank1.account_holder, bank1.balence)
bank1.display()
