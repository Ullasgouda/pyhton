class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

    def bread(self):
        self.bread_name = "no bread"
        print(f"{self.bread_name} is the bread name")


class Dog(Animal):

    def bite(self):
        print(f"{self.name} doesn't bite")

    def bread(self, bread_name):
        if bread_name is not None:
            self.bread_name = bread_name
            print(f"{self.bread_name} is the bread name")
        else:
            super().bread()


d = Dog("Rooby")

d.bite()
d.bread(None)
d.eat()
