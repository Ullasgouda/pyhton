# Program 3: Vehicle Management System
# Create:
# - Vehicle
# - Car
# - Bike
# - HybridVehicle
# Requirements:
# - Vehicle should contain brand.
# - Car should contain seating capacity.
# - Bike should contain mileage.
# - HybridVehicle should inherit from Car and Bike.
# - Display all properties.
class vehical:
    def __init__(self, brand_name):
        self.brand_name = brand_name

    def display(self):
        print(f"Brand name is : {self.brand_name}")


class car(vehical):
    def __init__(self, brand_name, setting_capacity):
        vehical.__init__(self, brand_name)
        self.setting_capacity = setting_capacity

    def display(self):
        vehical.display(self)
        print(f"The sitting capacity id : {self.setting_capacity}")


class bike(vehical):
    def __init__(self, brand_name, milage):
        vehical.__init__(self, brand_name)
        self.milage = milage

    def display(self):
        vehical.display(self)
        print(f"the bike have the milage of {self.milage}")


class hibread(car, bike):
    def __init__(self, brand_name, setting_capacity, milage):
        car.__init__(self, brand_name, setting_capacity)
        bike.__init__(self, brand_name, milage)

    def display(self):
        car.display(self)
        bike.display(self)


obj1 = hibread("BMW", 2, 9)
obj1.display()
