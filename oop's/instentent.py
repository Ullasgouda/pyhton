class student:
    # def state(self):
    #     self.name = input("Enter your name: ")
    #     self.roleno = int(input("Enter your roll number: "))

    def display(self):
        print("Name:", self.name)
        print("Roll number:", self.roleno)


stu1 = student()
# stu1.state()
stu1.name = input("Enter your name: ")
stu1.roleno = int(input("Enter your roll number: "))
stu1.display()
stu2 = student()
# stu2.state()
stu2.name = input("Enter your name: ")
stu2.roleno = int(input("Enter your roll number: "))
stu2.display()
