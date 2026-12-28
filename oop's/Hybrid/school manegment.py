# Program 2: School Management
# Create:
# - Person
# - Student
# - Teacher
# - TeachingAssistant
# Display the details of a teaching assistant.

class person:
    def __init__(self, name, age, tname, tage):
        self.name = name
        self.age = age
        self.tname = tname
        self.tage = tage

    def display(self):
        pass


class student(person):
    def __init__(self, name, age, tname, tage, studentid):
        person.__init__(self, name, age, tname, tage)
        self.studentid = studentid

    def display(self):
        print(f"Name of the student is {self.name} and he is {self.age} old")
        print(f"Student ID: {self.studentid}")


class teacher(person):
    def __init__(self, name, age, tname, tage, no_of_student, techerid):
        person.__init__(self, name, age, tname, tage)
        self.no_of_student = no_of_student
        self.teacherid = techerid

    def display(self):
        print(f"Name of the teacher is {self.tname} and age is {self.tage}")
        print(f"Number of students: {self.no_of_student}")
        print(f"Teacher ID: {self.teacherid}")


class TeachingAssistant(student, teacher):
    def __init__(self, name, age, tname, tage, studentid, no_of_student, techerid):
        student.__init__(self, name, age, tname, tage, studentid)
        teacher.__init__(self, name, age, tname, tage, no_of_student, techerid)

    def display(self):
        teacher.display(self)
        student.display(self)


name = input("name: ")
age = int(input("age: "))
tname = input("Teacher name: ")
tage = int(input("Teacher age: "))
sid = int(input("Student ID: "))
no_stu = int(input("Number of students: "))
tid = int(input("Teacher ID: "))

obj1 = TeachingAssistant(name, age, tname, tage, sid, no_stu, tid)
obj1.display()
