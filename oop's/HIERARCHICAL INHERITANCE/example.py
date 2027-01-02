class company:
    def __init__(self, empid, empname, sal):
        self.empid = empid
        self.empname = empname
        self.sal = sal

    def display(self):
        print(
            f"Employe ID: {self.empid}\nEmploye name: {self.empname}\nSalary: {self.sal}")


class maneger(company):
    def __init__(self, empid, empname, sal, team_size):
        super().__init__(empid, empname, sal)
        self.team_size = team_size

    def display(self):
        super().display()
        print(f"The teamsize: {self.team_size}")


class deveoleper(company):
    def __init__(self, empid, empname, sal, programing_lang):
        super().__init__(empid, empname, sal)
        self.programing_lang = programing_lang

    def display(self):
        super().display()
        print(f"Programing Language : {self.programing_lang}")


class tester(company):
    def __init__(self, empid, empname, sal, testing_type):
        super().__init__(empid, empname, sal)
        self.testing_type = testing_type

    def display(self):
        super().display()
        print(f"Testing type : {self.testing_type}")


empid = input("Enter the empid :")
empname = input("Enter the emp name : ")
sal = int(input("Enter the sal : "))
obj1 = tester(empid, empname, sal, "automition")
obj2 = deveoleper(empid, empname, sal, "Python")
obj3 = maneger(empid, empname, sal, 30)
obj1.display()
obj2.display()
obj3.display()
