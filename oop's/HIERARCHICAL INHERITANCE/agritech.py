class crop:
    count = 0

    def __init__(self, acr):
        self.acr = acr
        crop.count += 1

    @classmethod
    def counting(cls):
        return crop.count


class wheat(crop):
    def __init__(self, acr):
        super().__init__(acr)

    @staticmethod
    def moistuer_chuck(moistur):
        if moistur > 60 and moistur < 100:
            print("Its having good water content(wheat) ")
        else:
            print("its not good (wheat)")

    @classmethod
    def counting(cls):
        print(crop.counting(), "weat")


class rice(crop):
    def __init__(self, acr):
        super().__init__(acr)

    @staticmethod
    def moistuer_chuck(moistur):
        if moistur > 60 and moistur < 100:
            print("Its having good water content(rice) ")
        else:
            print("its not good (rice)")

    @classmethod
    def counting(cls):
        print(crop.counting(), "rice")


class corn(crop):
    def __init__(self, acr):
        super().__init__(acr)

    @staticmethod
    def moistuer_chuck(moistur):
        if moistur > 60 and moistur < 100:
            print("Its having good water content(corn) ")
        else:
            print("its not good (corn)")

    @classmethod
    def counting(cls):
        print(crop.counting(), "corn")


obj1 = corn(4)
obj2 = wheat(5)
obj3 = rice(7)
obj1.moistuer_chuck(80)
obj1.counting()
obj2.moistuer_chuck(90)
obj2.counting()
obj3.moistuer_chuck(30)
obj3.counting()
