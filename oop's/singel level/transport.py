# <!-- 3. A transport company manages vehicles.
# The base Vehicle class stores vehicle number, fuel capacity, and mileage. A Car subclass adds brand and trip calculation.
# Question: Write a program to calculate how much fuel a car consumes for a 500 km trip if mileage is 25 km/litre.  -->
class vehical:
    def __init__(self, vehical_number, fuel_capacity, mileage):
        self.vehical_number = vehical_number
        self.fuel_capacity = fuel_capacity
        self.mileage = mileage


class car(vehical):
    def __init__(self, vehical_number, fuel_capacity, mileage, brand):
        super().__init__(vehical_number, fuel_capacity, mileage)
        self.brand = brand

    def trip_charge(self, km):
        self.km = km
        return (self.km/self.mileage)*110.80


obj1 = car("ka051854", 10, 25, "BMW")
print(obj1.trip_charge(500))
