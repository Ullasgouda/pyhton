# 9. A hotel manages rooms. The base Room class stores room number and price per night
# . A DeluxeRoom subclass adds extra services.
# Question: Write a program to calculate the total cost of a 3-night stay in \
#     a deluxe room priced ₹2000 per night with ₹1500 extra services.
class Room:
    def __init__(self, room_no, price):
        self.room_no = room_no
        self.price = price

    def calculate_cost(self, nights):
        return self.price * nights


class DeluxeRoom(Room):
    def __init__(self, room_no, price, extra_services):
        super().__init__(room_no, price)
        self.extra_services = extra_services

    def total_cost(self, nights):
        return self.calculate_cost(nights) + self.extra_services


room = DeluxeRoom(101, 2000, 1500)

total = room.total_cost(3)

print("Room Number:", room.room_no)
print("Price per Night:", room.price)
print("Number of Nights:", 3)
print("Extra Services:", room.extra_services)
print("Total Cost: ₹", total)
