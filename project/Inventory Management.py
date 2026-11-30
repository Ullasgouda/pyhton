# Inventory Management
# A shop wants to maintain its products.
# 1. Add Product
# 2. Update Stock
# 3. Sell Product
# 4. Check Stock
# 5. Display Inventory
# 6. Exit
prodect = {}


def det():
    print('''1. Add Product
            2. Update Stock
            3. Sell Product
            4. Check Stock
            5. Display Inventory
            6. Exit''')


def add_product():
    no = int(input("Enter the number of item u want to enter : "))
    for i in range(0, no):

        item_n = (input("enter the item name : "))
        if item_n not in prodect:
            price = int(input("Enter the price of the item : "))
            no_of_item = int(input("Enter the number of item : "))
            prodect[item_n] = [price, no_of_item]
            print(prodect)
        else:
            print("Item alrady exist ")


def Update_Stock():
    item = input("Enter which item u want to update ")
    if item in prodect.keys():
        val = int(input(
            "do u wnat update price press 1 if u want to update quantity press 2 if u want to update price press 3 if u want to update both "))
        if val == 1:
            upq = int(input("ENter the updated value "))
            prodect[item][1] = upq
            print("Updated Product:", prodect)
        elif val == 2:
            upp = int(input("Enter the updated price "))
            prodect[item][0] = upp
            print("Updated Product:", prodect)
        elif val == 3:
            upq1 = int(input("Enter the updated quantity : "))
            upp1 = int(input("Enter the updated price :"))
            prodect[item][1] = upq1
            prodect[item][0] = upp1
            print("Updated Product:", prodect)
        else:
            print("invalid !!!!!")
    else:
        print("invalid!!!!")


def Sell_Product():
    item = input("What item u want to sell : ")
    print(prodect)
    if item in prodect:
        con = int(input("how much did u sell : "))
        if prodect[item][1] > con:
            prodect[item][1] = prodect[item][1]-con
            print(prodect)
        else:
            print("invalid")


def chuck_stock():
    item = input("Enter the item name : ")
    if item in prodect:
        if prodect[item][1] >= 1:
            print(prodect[item][1])
        else:
            print("item is out of stock !!!")


def Display_Inventory():
    print(list(prodect))


while (True):
    det()
    num = int(input("Enter the which on u want to know in numbers : "))
    if num == 1:
        add_product()
    elif num == 2:
        Update_Stock()
    elif num == 3:
        Sell_Product()
    elif num == 4:
        chuck_stock()
    elif num == 5:
        Display_Inventory()
    else:
        exit()
