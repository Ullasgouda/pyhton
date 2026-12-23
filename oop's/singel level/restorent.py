# 5. A restaurant manages menu items.
# # The base MenuItem class stores name and price. A ComboMeal subclass stores multiple items and calculates total.
# Question: Write a program to calculate the total cost of a combo meal containing 3 items priced ₹120, ₹150, and ₹200.
class menuitem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display(self):
        print(
            f"Name of the book is : {self.name}\nThe privce of the book is : {self.price}")


class combo_menu(menuitem):
    def combo(self):
        dis = {
            "Combo 1": [
                {"Veg Burger": 120},
                {"French Fries": 150},
                {"Coke": 220}
            ],

            "Combo 2": [
                {"Chicken Burger": 180},
                {"French Fries": 150},
                {"Pepsi": 210}
            ],

            "Combo 3": [
                {"Masala Dosa": 190},
                {"Idli": 80},
                {"Coffee": 70}
            ]
        }
        for combo, items in dis.items():
            print(combo)
            for item in items:
                for name, price in item.items():
                    print(name, ":", price, ",", end=" ")
            print()
        choice = input("Which combo u want sir (1,2,3)")
        if choice == "1":
            print(
                dis["Combo 1"][0]["Veg Burger"]
                + dis["Combo 1"][1]["French Fries"]
                + dis["Combo 1"][2]["Coke"]
            )
        elif choice == "2":
            print(

                f"Total: ₹{dis['Combo 2'][0]['Chicken Burger'] + dis['Combo 2'][1]['French Fries'] + dis['Combo 2'][2]['Pepsi']}")

        elif choice == "3":
            print(
                f"Total: ₹{dis['Combo 3'][0]['Masala Dosa'] + dis['Combo 3'][1]['Idli'] + dis['Combo 3'][2]['Coffee']}")
        else:
            return combo_menu(menuitem)


obj1 = combo_menu("ullas", "100")
obj1.combo()
