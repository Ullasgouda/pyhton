class mobil():
    def state(selef, brand, price):
        selef.brand = brand
        selef.price = price

    def show_mobile(selef):
        print(f"Your phone brand is {selef.brand} of price {selef.price}")


mob = mobil()
mob.brand = input("Enter the brand name :")
mob.price = input("what is the price of the phone : ")
mob.state(mob.brand, mob.price)
mob.show_mobile()
