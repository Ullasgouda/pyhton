# The director wants to know how many therapy sessions are conducted overall,
# and whether patient IDs are valid before scheduling.
# 		o	Base class: TherapySession → Derived: Physiotherapy, OccupationalTherapy
# 		o	Task: Write a class method to count sessions and a static method to validate
#           patient IDs.


class therapysetion:
    count = 0

    def __init__(self, id):
        self.id = id
        therapysetion.count += 1

    @classmethod
    def couting_of_patent(cls):
        print("Total number of sessions:", therapysetion.count)

    def display(self):
        print("ID:", self.id)


class physiotherapy(therapysetion):

    def __init__(self, id):
        super().__init__(id)

    def display(self):
        super().display()

    @staticmethod
    def validation(id):
        if len(str(id)) == 5:
            print("Valid")
        else:
            print("Invalid")


class occupational(therapysetion):

    def __init__(self, id):
        super().__init__(id)

    def display(self):
        super().display()

    @staticmethod
    def validation(id):
        if len(str(id)) == 5:
            print("Valid")
        else:
            print("Invalid")


obj1 = occupational(2002)
obj2 = physiotherapy(20002)
obj3 = physiotherapy(20003)
obj4 = physiotherapy(20004)
obj5 = physiotherapy(20005)

obj1.display()
obj1.validation('12345')

obj2.display()
obj2.validation('122222345')

therapysetion.couting_of_patent()
