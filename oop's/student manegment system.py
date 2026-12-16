# """Scenario
# A school wants to develop a student management system. Every student has individual details, but all students belong to the same school.

# Create a class called Student.
# Requirements
# 1. Create a class variable:
#    - school_name = "ABC International School"
# 2. Create a constructor with the following instance variables:
#    - student_name
#    - roll_number
#    - marks
# 3. Create an instance method display_details():
#    - Display student name, roll number and marks.
# 4. Create an instance method update_marks(new_marks):
#    - Update the marks of a particular student.
# 5. Create a class method change_school_name(new_name):
#    - Update the school name for all students.
# 6. Create a static method check_result(marks):
#    - If marks are greater than or equal to 35, return "Pass".
#    - Otherwise, return "Fail".
# Test Cases
# s1 = Student("Pradeep", 101, 85)
# s2 = Student("Rahul", 102, 28)
# s1.display_details()
# s2.display_details()
# s1.update_marks(95)
# print(Student.check_result(s1.marks))
# print(Student.check_result(s2.marks))
# Student.change_school_name("XYZ School")
# print(Student.school_name)
# """
class student:
    school_name = "ABC International School"

    def __init__(selef, student_naem, roll_number, marks):
        selef.student_naem = student_naem
        selef.roll_number = roll_number
        selef.marks = marks

    def display_details(selef):
        print(
            f"Stdent name : {selef.student_naem}\nRoll Number : {selef.roll_number}\nMarks : {selef.marks}")

    def update_marks(selef, new_marks):
        selef.new_marks = new_marks
        print(f"The upadated marks is : {selef.new_marks}")

    @classmethod
    def change_school_name(clc, new_name):
        clc.new_name = new_name
        print(f"your school name is : {clc.new_name}")

    @staticmethod
    def check_result(marks):
        if marks >= 35:
            return "Pass"

        else:
            return "Fail"


s1 = student("Pradeep", 101, 85)
s2 = student("Rahul", 102, 28)
s1.display_details()
s2.display_details()
s1.update_marks(95)
print(student.check_result(s1.marks))
print(student.check_result(s2.marks))
student.change_school_name("XYZ School")
print(student.school_name)
