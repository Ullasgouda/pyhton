class student:
    def detialis(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")


ste1 = student()
ste1.name = input("Enter your name: ")
ste1.age = int(input("Enter your age: "))
ste1.detialis(ste1.name, ste1.age)
ste1.display()
print(hasattr(ste1, 'name'))
print(getattr(ste1, 'age'))
(setattr(ste1, 'age', 20))

print(getattr(ste1, 'age'))
