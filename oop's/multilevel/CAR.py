# . A factory produces vehicles, then cars, and finally electric cars.
# Inheritance Chain: Vehicle → Car → ElectricCar
# Class Method: Track how many cars of each type are manufactured.
# Static Method: Validate if a given battery capacity is realistic (>30 kWh).
# Question: Build the hierarchy. Use the class method to count vehicles. Use the static
# method to check battery capacity for electric cars.
# class vehical:
#     countc = 0
#     counte = 0

#     def __init__(self, name):
#         self.name = name

#     @classmethod
#     def countte(clc):
#         clc.counte += 1

#     @classmethod
#     def countt(clc):
#         clc.countc += 1

#     @classmethod
#     def display(clc):
#         print(f"the number of vehical manufactur is : {clc.countc}")
#         print(
#             f"the number of electric vehical are manufactur is : {clc.counte}")

#     @staticmethod
#     def baterycapacity(capacity):
#         if capacity < 30:
#             print("Its valid battery")
#         else:
#             print("it's invalid battery")


# class car(vehical):
#     def __init__(self, name):
#         super().__init__(name)

#     @classmethod
#     def countt(clc):
#         super().countt()


# class electric(car):
#     def __init__(self, name):
#         super().__init__(name)

#     @classmethod
#     def countte(clc):
#         super().countte()


# obj1 = electric("MG ev")
# obj2 = car("Shift")
# obj3 = car("Honda city")
# obj3 = electric("TATA seira")
# obj3.display()
# obj1.baterycapacity(1000)
# obj3.baterycapacity(29)

class vehical:
    countc = 0
    counte = 0

    def __init__(self, name):
        self.name = name

    @classmethod
    def countte(cls):
        cls.counte += 1

    @classmethod
    def countt(cls):
        cls.countc += 1

    @classmethod
    def display(cls):
        print("Total cars:", cls.countc)
        print("Total electric cars:", cls.counte)

    @staticmethod
    def baterycapacity(capacity):
        if capacity > 30:
            print("Its valid battery")
        else:
            print("Its invalid battery")


class car(vehical):
    def __init__(self, name):
        super().__init__(name)

    @classmethod
    def countt(cls):
        super().countt()


class electric(vehical):
    def __init__(self, name):
        super().__init__(name)
        vehical.countte()


obj1 = electric("MG EV")
obj2 = car("Swift")
obj3 = car("Honda City")
obj4 = electric("TATA Sierra")
obj5 = electric("sdfghj")

vehical.display()

vehical.baterycapacity(1000)
vehical.baterycapacity(29)
