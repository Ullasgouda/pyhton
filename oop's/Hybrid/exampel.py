# stntax
class a:
    def display(self):
        print("a")


class b(a):
    def display(self):
        super().display()
        print("b")


class c(a):
    def display(self):
        super().display()
        print("c")


class d(c, b):
    def display(self):
        super().display()
        print("d")


obj1 = d()
obj1.display()
