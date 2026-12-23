# 7. An e-commerce site sells products.
# The base Product class stores product ID, price, and stock. A DiscountedProduct subclass applies discounts.
# Question: Write a program to calculate the final price of a product costing ₹2000 with a 15% discount.
class prodect:
    def __init__(self, prodect_ID, price, stock):
        self.prodect_id = prodect_ID
        self.price = price
        self.stock = stock

    def display(self):
        print(
            f"Prodect_ID: {self.prodect_id}\nPrice: {self.price}\nstock : {self.stock}")


class sicountprodect(prodect):
    def discount(self):
        discounts = self.price-self.price*0.15
        print(discounts)


obj1 = sicountprodect("QM123", 20000, "Present")
obj1.display()
obj1.discount()
