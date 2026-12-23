# 2. A hospital tracks patients.
# The base Patient class stores name, age, and medical history. An InPatient subclass adds room number and daily charges.
# Question: Create a program to calculate the total bill for an inpatient who stayed for 7 days at ₹1500 per day.
class hospital:
    def __init__(self, name, age, medical_history):
        self.name = name
        self.age = age
        self.medical_history = medical_history

    def disply(self):
        print(self.name)
        print(self.age)
        print(self.medical_history)


class patient(hospital):
    def __init__(self, name, age, medical_history, room_number):
        self.room_number = room_number
        super().__init__(name, age, medical_history)

    def charges(self, number_of_days):
        self.number_of_days = number_of_days
        self.type = input(
            "Enter the type of the room you are in (genral,vip,vvip): ").lower()
        if self.type.startswith("g"):
            return self.number_of_days*1000
        elif self.type.startswith("vi"):
            return self.number_of_days*5000
        elif self.type.startswith("vv"):
            return self.number_of_days*10000
        else:
            return self.charges(days)


name = input("Enter the name of the patient : ")
age = int(input("Enter the age of the patient :"))
time = (input("Did u visit over hospital before : (yes,no)")).lower()
if time == "yes":
    history = input("Did u bring your report (yes,no): ").lower()
    if history == "yes":
        print("okey mam wait for a min ")
else:
    history = print("u need to pay 100RS")
room = 102
obj1 = patient(name, age, history, room)
obj1.disply()
days = int(input("enter the number of day u r been admited : "))
print(obj1.charges(days))
