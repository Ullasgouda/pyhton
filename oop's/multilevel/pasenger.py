# 6. A passenger books a flight, then an international flight requiring passport validation.
# Inheritance Chain: Flight → PassengerFlight → InternationalFlight
# Class Method: Count total flights booked.
# Static Method: Validate if a passport number length is exactly 8 characters.
# Question: Build the hierarchy. Use the class method to track bookings. Use the static
# method to validate passport numbers.
class flight:
    countp = 0
    counti = 0

    @classmethod
    def countpasenger(cls):
        flight.countp += 1

    @classmethod
    def countinernational(cls):
        flight.counti += 1

    @classmethod
    def display(cls):
        print(f"Number pasengrtr in the pasenger flight are {flight.countp}")
        print(
            f"Number of pasenge in the international flight are {flight.counti}")

    @staticmethod
    def validation(passportnumber):
        if len(str(passportnumber)) == 8:
            print("Its valid ")
        else:
            print("Its invalid ")


class passengrtflight(flight):
    def __init__(self):
        super().__init__()
        flight.countpasenger()


class iternationalflight(flight):
    def __init__(self):
        super().__init__()
        flight.countinernational()


obj1 = iternationalflight()
obj2 = passengrtflight()
obj2 = passengrtflight()
obj2 = passengrtflight()
obj2 = passengrtflight()
obj1.display()
obj2.display()
obj1.validation(124567987698798798798)
obj2.validation(12345678)
