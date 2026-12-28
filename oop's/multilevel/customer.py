# 5. A customer buys products, then electronics, and finally smartphones.
# Inheritance Chain: Product → Electronics → Smartphone
# Class Method: Track total products sold.
# Static Method: Validate if a discount percentage is between 0–50 % .
# Question: Implement the hierarchy. Use the class method to count sales. Use the static
# method to check discount validity.


class Product:
    count = 0

    @classmethod
    def countt(cls):
        Product.count += 1

    @classmethod
    def display(cls):
        print("Total products sold:", Product.count)

    @staticmethod
    def validation(discount):
        if 0 <= discount <= 50:
            print("Valid discount")
        else:
            print("Invalid discount")


class Electronics(Product):
    def __init__(self):
        self.countt()


class Smartphone(Electronics):
    def __init__(self):
        super().__init__()


obj1 = Smartphone()
obj2 = Smartphone()
obj3 = Electronics()

Product.display()

obj1.validation(49)
obj1.validation(60)
