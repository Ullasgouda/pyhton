class emp():
    def state(self):
        self.empid = input("Enter your employee id: ")
        self.name = input("Enter your name: ")
        self.sal = input("Enter your salary: ")

    def display(self):
        # print("Employee id:", self.empid)
        print("Name:", self.name)
        print("Salary:", self.sal)


emp1 = emp()
emp1.state()
emp1.display()
