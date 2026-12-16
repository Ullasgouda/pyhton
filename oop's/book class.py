class book():
    def state(selef):
        selef.title = input("Enter the title : ")
        selef.auther = input("Enter the author : ")

    def disply(selef):
        print(selef.title)
        print(selef.auther)


book1 = book()
book1.state()
book1.disply()
