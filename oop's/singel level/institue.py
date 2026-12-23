# 6. An institute offers courses.
# The base Course class stores course name and duration. An OnlineCourse subclass adds platform and fee details.
# Question: Create a program to calculate average fee per student if 50 students enroll in a course costing ₹1,00,000 in total.
class course:
    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration


class online(course):
    def __init__(self, course_name, duration, platform, fee, no_of_students):
        super().__init__(course_name, duration)
        self.platform = platform
        self.fee = fee
        self.no_of_students = no_of_students

    def avg(self):
        average = self.fee/self.no_of_students
        print(f"The average of the student fee is {average}")


obj1 = online("PSE", "6months", "VTU", 100000, 50)
obj1.avg()
