# Problem Statement
# An automobile manufacturing company wants to develop a Vehicle Management System to maintain
# information about different types of vehicles.
# The company manufactures cars, bikes, trucks, and electric vehicles.
# All vehicles share some common characteristics, but certain vehicles have additional features and
# functionalities.
# The company wants to organise its vehicle information using an appropriate inheritance structure.
# Requirements
# 1. Every vehicle must maintain its brand, model, manufacturing year, and price.
# 2. Cars must maintain seating capacity and fuel type.
# 3. Bikes must maintain engine capacity and bike category.
# 4. Trucks must maintain loading capacity and number of wheels.
# 5. Electric vehicles must maintain battery capacity and charging time.
# 6. Some vehicle categories share additional characteristics that should not be unnecessarily repeated.
# 7. Each vehicle type must display its complete information.
# 8. Each vehicle should perform operations appropriate to its category.
# 9. The system should support multiple vehicle objects.
# 10. The company should be able to introduce new vehicle categories without unnecessarily duplicating
# existing code.
# Analyse the vehicle relationships and design an appropriate class hierarchy to represent the company's
# manufacturing structure.
class vehical:
    branded = []

    def __init__(self, brand, model, manufactering_year, price):
        self.brand = brand
        self.model = model
        self.manufacturing_year = manufactering_year
        self.price = price
        # vehical.branded.append(self.brand)

    def chucking_of_brand(self):

        if self.brand in vehical.branded:
            print("we have alrady this brand ")
        else:
            vehical.branded.append(self.brand)

    def display(self):
        return f"Brand:{self.brand}\nModel:{self.model}\nManufacturing Year : {self.manufacturing_year}\nPrice :{self.price}"


class car(vehical):
    def __init__(self, brand, model, manufactering_year, price, capacity, full_type):
        super().__init__(brand, model, manufactering_year, price)
        self.capacity = capacity
        self.full_type = full_type

    def chucking_of_brand(self):
        super().chucking_of_brand()

    def display(self):
        print(
            f"{super().display()}\nCapacity :{self.capacity}\nFull tyoe :{self.full_type}")


class bike(vehical):
    def __init__(self, brand, model, manufactering_year, price, capacity, bike_catagary):
        super().__init__(brand, model, manufactering_year, price)
        self.capacity = capacity
        self.bike_catagary = bike_catagary

    def chucking_of_brand(self):
        super().chucking_of_brand()

    def display(self):
        print(
            f"{super().display()}\nCapacity :{self.capacity}\nBike Catagary : {self.bike_catagary}")


class truck(vehical):
    def __init__(self, brand, model, manufactering_year, price, load_capacity, number_of_wheels):
        super().__init__(brand, model, manufactering_year, price)
        self.load_capcity = load_capacity
        self.number_of_wheels = number_of_wheels

    def chucking_of_brand(self):
        super().chucking_of_brand()

    def display(self):
        print(f"{super().display()}\nTruck Load Capacity : {self.load_capcity}\nNumber of wheels in truck :{self.number_of_wheels}")


class EV(vehical):
    def __init__(self, brand, model, manufactering_year, price, bttery_capacity, charging_time):
        super().__init__(brand, model, manufactering_year, price)
        self.battery_capacity = bttery_capacity
        self.charging_time = charging_time

    def chucking_of_brand(self):
        super().chucking_of_brand()

    def display(self):
        print(f"{super().display()}\nBattery Capacity : {self.battery_capacity}\nCharging_timr : {self.charging_time}")


obj1 = truck("ashoka", "v12", "2026", "24.4lak", "2T", 10)
obj1.chucking_of_brand()
obj1.display()
obj2 = bike("Royal Enfiled ", "bullet 350", "2022",
            "2.75lack", "5.3L", "cruse bikr")
obj2.chucking_of_brand()
obj2.display()
obj3 = car("Maruthy Suzuki", "alto 800", "2010", "4.7lack", "10L", "petrol")
obj3.chucking_of_brand()
obj3.display()
obj4 = EV("OLA", "A1", "2022", "2.1Lack", "20000MaH", "7Hours")
obj4.chucking_of_brand()
obj4.display()
obj5 = EV("OLA", "A1", "2022", "2.1Lack", "20000MaH", "7Hours")
obj5.chucking_of_brand()
obj5.display()
