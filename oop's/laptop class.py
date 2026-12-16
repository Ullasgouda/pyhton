class laptop():
    def state(selef):
        selef.brand = input("Entr the brand name : ")
        selef.ram = input("Enter the ram: ")

    def display(selef):
        print(selef.brand)
        print(selef.ram)


lap = laptop()
lap.state()
lap.display()
