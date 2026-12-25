# 4. A hospital has departments, and each department has doctors.
# Inheritance Chain: Hospital → Department → Doctor
# Class Method: Count total doctors across all departments.
# Static Method: Validate if a doctor’s license number follows a format (e.g., starts with
# “DOC” and has 5 digits).
# Question: Create the hierarchy. Use the class method to track doctors. Use the static
# method to validate license numbers.
class Hospital:
    count = 0

    def __init__(self, name):
        self.name = name

    @classmethod
    def countd(clc):
        clc.count += 1

    @classmethod
    def display(clc):
        print(f"Number of the docter : {clc.count}")

    @staticmethod
    def vlaidation(name):
        if name[0:4] == "DOC":
            print("Its vlaid name")
        else:
            print("Its not vlaid name ")


class Department(Hospital):
    def __init__(self, name, dname):
        self.dname = dname
        super().__init__(name)


class doctor(Department):
    def __init__(self, name, dname):
        super().__init__(name, dname)
        Hospital.countd()

    @staticmethod
    def valid(lic):
        if len(lic) == 5:
            print("valid")
        else:
            print("invalid")


obj1 = doctor("sparsha", "gynocogist")
obj5 = doctor("sparsha", "gynocogist")
obj4 = doctor("sparsha", "gynocogist")
obj3 = doctor("sparsha", "gynocogist")
obj2 = doctor("sparsha", "gynocogist")
obj1.valid("12345")
obj1.display()
obj2.valid("12345")
obj2.display()
obj3.valid("12345")
obj3.display()
obj4.valid("12345")
obj4.display()
