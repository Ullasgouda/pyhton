
# 2. A new telescope needs calibration. The Optics class adjusts lenses, while the Sensor
# class adjusts sensitivity. Both have calibrate(). The SpaceTelescope class inherits
# from both.
# Question: How can the telescope combine both adjustments when calibrate() is
# called?
# Hint: Use super() in each parent so the final calibration factor is the sum of both.
class Optics:
    def __init__(self, gage, gage1):
        self.gage = gage
        super().__init__(gage1)

    def calibration(self):
        if self.gage == 100:
            print("its perfectly calibrated")
            return super().calibration()


class Sensor:
    def __init__(self, gage1):
        self.gage1 = gage1

    def calibration(self):
        if self.gage1 == 100:
            print("its perfectly calibrated")


class SpaceTelescope(Optics, Sensor):
    def __init__(self, gage, gage1):
        super().__init__(gage, gage1)

    def chucking_calibration(self):
        if self.gage == self.gage1 == 100:
            print(
                f"the claibration rating of bot are {self.gage}% and {self.gage1}")
            print("The calibration is perfect ")
        else:
            print(
                f"the claibration rating of bot are {self.gage}% and {self.gage1}")
            print("The claibration is not perfect")


obj1 = SpaceTelescope(100, 90)
obj2 = SpaceTelescope(100, 100)
obj1.chucking_calibration()
obj2.chucking_calibration()
