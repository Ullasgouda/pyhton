# 2. Meera joins a university as a student, then becomes a graduate student, and later a
# PhD candidate.
# Inheritance Chain: Person → Student → PhDCandidate
# Class Method: Count how many students are enrolled in the university.
# Static Method: Validate if a thesis title length is greater than 20 characters.
# Question: Implement the hierarchy. Use the class method to track enrollment. Use the
# static method to check thesis titles. Demonstrate with multiple students.
class person:
    conunt = 0

    def __init__(self, name, title):
        self.name = name
        self.title = title
        person.count()

    @classmethod
    def count(clc):
        person.conunt += 1

    @staticmethod
    def display():
        print(f"{person.conunt}")

    @staticmethod
    def lengthOfTitel(titel):
        length = len(titel)
        if length > 20:
            print(f"It is valid ")
        else:
            print(f"It's not valid ")


class student(person):
    def __init__(self, name, title):
        super().__init__(name, title)
        self.title = title


class phdholder(student):

    def __init__(self, name, title):
        super().__init__(name, title)
        self.title = title


obj1 = phdholder("ullas", "ersfdgx")
obj2 = phdholder("ullas", "sdfgjkilkjghfdsfghjkl")
obj3 = phdholder("ullas", "sfdgthyjukik")
obj3.display()
person.lengthOfTitel(obj1.title)
person.lengthOfTitel(obj2.title)
person.lengthOfTitel(obj3.title)
