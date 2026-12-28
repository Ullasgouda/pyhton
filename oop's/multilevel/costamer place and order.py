# 10. A customer places an order, then an online order, and finally an express order.
# Inheritance Chain: Order → OnlineOrder → ExpressOrder
# Class Method: Count total orders placed.
# Static Method: Validate if delivery time is feasible (<60 minutes).
# Question: Build the hierarchy. Use the class method to track orders. Use the static
# method to check delivery times.
class order:
    countonline = 0
    countexpress = 0

    @classmethod
    def counto(cls):
        order.countonline += 1

    @classmethod
    def counteo(cls):
        order.countexpress += 1

    @classmethod
    def display(cls):
        print(f"{order.countonline},{order.countexpress}")

    @staticmethod
    def valiadtion(time):
        if time < 61:
            print("Its valid")
        else:
            print("Its not valid")


class onlineorder(order):
    def __init__(self):
        super().__init__()
        order.counto()


class ExpressOrder(order):
    def __init__(self):
        super().__init__()
        order.counteo()


obj1 = ExpressOrder()
obj1 = onlineorder()
obj1 = onlineorder()
obj1 = onlineorder()
obj1 = onlineorder()
obj1.display()
obj1.valiadtion(8)
