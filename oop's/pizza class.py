class pizza():
    def state(selef):
        selef.size = input(
            "Enter the size of the pizza (small,mediam ,large ):  ")
        selef.toping = input("Enter the topings ")

    def disply(selef):
        print(selef.size)
        print(selef.toping)


pizz1 = pizza()
pizz1.state()
pizz1.disply()
