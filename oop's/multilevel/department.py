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
    def


class Department:
