class student:
    count = 0

    def display_details(self):
        student.count += 1
        print("Student ", student.count, ":", student.count)
        print("Student Name:", self.name)
        print("Student Age:", self.age)
        print("Student Roll Number:", self.roll_number)
        print("Student Course:", self.course)

    def update_details(self, name, age, roll_number, course):
        print("Update Student Details:")
        self.name = name
        self.age = age
        self.roll_number = roll_number
        self.course = course
        self.course = input("Enter your course: ")


name = input("Enter your name: ")
stu = student()
stu.name = name
stu.age = int(input("Enter your age: "))
stu.roll_number = input("Enter your roll number: ")
stu.course = input("Enter your course: ")
stu1 = student()
stu1.name = name
stu1.age = int(input("Enter your age: "))
stu1.roll_number = input("Enter your roll number: ")
stu1.course = input("Enter your course: ")
stu1.display_details()
stu1.update_details(stu.name, stu.age, stu.roll_number, stu.course)
stu1.display_details()
# stu.student_details(name)
stu.display_details()
stu.update_details(stu.name, stu.age, stu.roll_number, stu.course)
stu.display_details()
print(hasattr(stu, 'name'))
print(getattr(stu, 'age'))
(setattr(stu, 'age', 20))

print(getattr(stu, 'age'))
