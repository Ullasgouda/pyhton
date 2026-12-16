class institute:
    name = "RCB"
    location = "Bangalore"

    def self_intro(self, name, location):
        self.name = name
        self.location = location
        print(
            f"Institute name is {self.name} and it is located in {self.location}")

    @classmethod
    def institutes(cls, new_name):
        print(
            f"Institute name is {cls.name},{new_name} is the new name of institute")


obj1 = institute()
obj1.self_intro("RCB", "Bangalore")
obj1.institutes("RCB College")
