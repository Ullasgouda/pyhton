# 4. A library sells books. The base Book class stores title, author, and price. An EBook subclass adds file size and discount.
# Question: Create a program to apply a 10% discount on an ebook priced at ₹400 and display the final price.
class book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display(self):
        print(
            f"titel of the book is : {self.title}\nThe author name is : {self.author}\nThe price of the book is : {self.price}")


class ebook(book):
    def __init__(self, title, author, price, file):
        super().__init__(title, author, price)
        self.file = file

    def chuck(self):
        asking = input("Do u want to by EBook or nornmal book : ").lower()
        if asking.startswith("e"):
            print("thre EBook have the discount of 10%")
            discount = self.price*0.10
            print(
                f"The price befor the discount is {self.price} and after dicount is {self.price-discount}")
        else:
            print(f"Okey sir your book price is {self.price}")


title = input("Sir can u say name of the book : ")
author = input("Sir can u say the author name : ")
price = int(input("Sir can u pleas say the price which is mention there : "))
obj1 = ebook(title, author, price, None)
obj1.display()
obj1.chuck()
