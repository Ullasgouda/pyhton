# Program 1: Employee Management
# Create the following classes:
# - Person
# - Employee
# - Manager
# - TeamLeader
# Requirements:
# - Person should contain name and age.
# - Employee should contain employee ID.
# - Manager should contain department.
# - TeamLeader should inherit from Employee and Manager.
# - Display all details.

class person:
    def __init__(self, name, age, **kwargs):
        self.name = name
        self.age = age

    def display(self):
        pass


class employee(person):
    def __init__(self, name, age, empid, **kwargs):
        super().__init__(name=name, age=age, **kwargs)
        self.empid = empid

    def display(self):
        super().display()
        print(f"name:{self.name}\nage:{self.age}")
        print(f"Employee ID: {self.empid}")


class maneger(person):
    def __init__(self, name, age, deptname, **kwargs):
        super().__init__(name=name, age=age, **kwargs)
        self.deptname = deptname

    def display(self):
        print(f"Department: {self.deptname}")


class TeamLead(employee, maneger):
    def __init__(self, name, age, empid, deptname):
        super().__init__(name=name, age=age, empid=empid, deptname=deptname)

    def display(self):
        super().display()


obj1 = TeamLead("Ullas", 20, "EMP101", "Developer")

obj1.display()
