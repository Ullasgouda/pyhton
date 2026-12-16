class car():
    # def state(self):
    #     self.name = input("Enter your brand: ")
    #     self.model = input("Enter your model: ")
    #     self.color = input("Enter your color: ")

    def display(self):
        print("Brand:", self.name)
        print("Model:", self.model)
        print("Color:", self.color)


car1 = car()
# car1.state()
car1.name = input("Enter your brand: ")
car1.model = input("Enter your model: ")
car1.color = input("Enter your color: ")
car1.display()
