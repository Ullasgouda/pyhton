# 9. A company hires employees, then developers, and finally senior developers.
# Inheritance Chain: Employee → Developer → SeniorDeveloper
# Class Method: Count total employees hired.
# Static Method: Validate if a programming language is in the company’s tech stack
# (Python, Java, C++).
# Question: Implement the hierarchy. Use the class method to track hires. Use the static
# method to validate programming languages.
class Employee:
    countd = 0
    countsd = 0

    @classmethod
    def countdeveloper(cls):
        Employee.countd += 1

    @classmethod
    def countSeniordeveloper(cls):
        Employee.countsd += 1

    @classmethod
    def display(cls):
        print(f"{Employee.countd},{Employee.countsd}")

    @staticmethod
    def varification(name):
        if name in ['Python', 'Java', 'C++']:
            print("its valid")
        else:
            print("its not valid ")


class developer(Employee):
    def __init__(self):
        super().__init__()
        Employee.countdeveloper()


class seniordevolper(Employee):
    def __init__(self):
        super().__init__()
        Employee.countSeniordeveloper()


obj1 = seniordevolper()
obj1 = developer()
obj1.display()
obj1.varification("Python")
