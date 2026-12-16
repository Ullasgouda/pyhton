class student:
    def __init__(self, name, role_number, marks, age):
        self.name = name
        self.role_number = role_number
        self.marks = marks
        self.age = age

    def display(self):
        print(f"Name: {self.name}")
        print(f"Role Number: {self.role_number}")
        print(f"Marks: {self.marks}")
        print(f"Age: {self.age}")


studente = []
while True:
    n = input("do u want yo add student (yes/no): ").lower()
    if n == 'yes':
        name = input("Enter your name: ")
        role_number = int(input("Enter your role number: "))
        marks = int(input("Enter your marks: "))
        age = int(input("Enter your age: "))
        studente.append(student(name, role_number, marks, age))
    else:
        for i in studente:
            i.display()
        exit()
