# # 8. An academy trains athletes, then runners, and finally marathon runners.
# # Inheritance Chain: Athlete → Runner → MarathonRunner
# # Class Method: Count how many athletes are registered.
# # Static Method: Validate if a marathon completion time is realistic (>2 hours).
# # Question: Build the hierarchy. Use the class method to track registrations. Use the
# # static method to check marathon times.
class athlete:
    countr = 0
    countmr = 0

    @classmethod
    def countrunner(cls):
        athlete.countr += 1

    @classmethod
    def countmarathorunner(cls):
        athlete.countmr += 1

    @classmethod
    def display(cls):
        print(f"{athlete.countr},{athlete.countmr}")


class runner(athlete):
    def __init__(self):
        super().__init__()
        athlete.countrunner()


class MarathonRunner(athlete):
    def __init__(self):
        super().__init__()
        athlete.countmarathorunner()

    @staticmethod
    def hour(houres):
        if houres > 2:
            print("Its valid")
        else:
            print("Its invalid")


obj1 = MarathonRunner()
obj2 = runner()
obj2 = runner()
obj2 = runner()
obj1.hour(4)
obj2.display()
