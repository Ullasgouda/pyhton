# Problem Statement
# A supermarket wants to replace its manual billing process with a Python-based Shopping and Billing
# Management System.
# Customers visit the supermarket, select different products, purchase multiple quantities, and make
# payments. The supermarket also needs to maintain product availability and provide discounts based on
# customer purchases.
# Your task is to develop an application that automates this entire process.
# System Requirements
# 1. The supermarket maintains information about different products, including product identification
# number, product name, category, price, and available quantity.
# 2. Customers should be able to view the available products and their prices.
# 3. Customers should be able to search for a particular product using its name or identification number.
# 4. Customers can select multiple products and specify the required quantity for each product.
# 5. Before accepting a purchase, the application must verify whether the requested quantity is
# available.
# 6. If the requested quantity exceeds the available stock, the application should display an appropriate
# message and allow the customer to try again.
# 7. The application should maintain a record of all selected products and their quantities.
# 8. After shopping, the application should calculate the total purchase amount.
# 9. The supermarket provides discounts according to the following business rules:
# Purchase  Amount
# Above  ₹10,000
# ₹5,000–₹10,000
# ₹2,000–₹4,999
# Below ₹2,000
# Discount
# 20%
# 15%
# 10%
# 0%
# 10. Customers who have premium membership receive an additional 5% discount on the amount
# remaining after the regular discount.
# 11. The application should calculate the final payable amount and accept the customer's payment.
# 12. If the payment amount is insufficient, the transaction should not be completed.
# 13. After successful payment, the available product quantities should be updated.
# 14. Finally, generate a detailed receipt containing customer information, purchased products,
# quantities, individual prices, total amount, discounts, and final payable amount.
store = {1: {"name": "panner 500gram", "category": "diry", "price": 260, "quantity": 100},
         2: {"name": "panner 1KG", "category": "diry", "price": 440, "quantity": 90},
         3: {"name": "Soya chunks 250grams", "category": "plant based", "price": 40, "quantity": 70},
         4: {"name": "Way protien ", "category": "diry", "price": 2600, "quantity": 70},
         5: {"name": "protien bar 10grams of protien", "category": "diry", "price": 80, "quantity": 200},
         6: {"name": "protien bar 20grams of protien", "category": "diry", "price": 160, "quantity": 200},
         7: {"name": "yogert 10grams protien ", "category": "diry", "price": 110, "quantity": 100},
         8: {"name": "Oats 1kg", "category": "palnt based ", "price": 430, "quantity": 100},
         9: {"name": "egg 12pic", "category": "diry", "price": 160, "quantity": 100},
         10: {"name": "egg 30pic", "category": "diry", "price": 260, "quantity": 100}
         }


def store_manedment():
    print("Hi sir/madam")
    name = input("May i know your name sir : ")
    for k, i in store.items():
        print(k)
        for k2, i1 in i.items():
            print(f"{k2}--{i1} ")
    prodect_number = int(input("Enter the number : "))
    for i in store.keys():
        if i == prodect_number:
            print(
                f"prodect name :{store[i]["name"]}\nprodect category: {store[i]["category"]}\nPrice of the prodect : {store[i]["price"]}\nsock: {store[i]["quantity"]}")
            # store_manedment()
    select_prodect = []
    print("By seeing the menu add the item by the prodect number : ")
    no_of_prodect = int(
        input("ENter the number of prodect u want to order  :"))
    for i in range(no_of_prodect):
        prodect_number = int(input("Enter the number : "))
        if prodect_number > 0 and prodect_number <= 10:
            prtion = int(input("How may portien u want sir "))
            store[prodect_number]["quantity"] = store[prodect_number]["quantity"]-prtion
            if store[prodect_number]["quantity"] > 0:
                select_prodect.append(prodect_number)
            else:
                print("the quntitye is out of stock ")
        else:
            print("invalid prodect id ")
            store_manedment()
    summ = 0
    for i in select_prodect:
        totat = store[i]["price"]*prtion
        summ += totat
    print(summ)
    if summ > 10000:
        discount = summ*0.2
    elif summ <= 10000 and summ > 5000:
        discount = summ*0.1
    elif summ <= 5000 and summ > 2000:
        discount = summ*0.05
    elif summ <= 2000 and summ > 1000:
        discount = summ * 0
    else:
        discount = 0
    total_discount = summ-discount
    membarship = input(
        f"{name} , do you won any membaership of the store(y/n) : ").lower()
    if membarship == "y":
        membarship_discount = total_discount*0.05
    else:
        membarship_discount = 0
    payment = input(
        "sir my i know your mode of payment (phonepay,nav,slice,banke ,card)")
    if payment in ("phonepay", "nav", "slice", "banke", "card"):
        pay = input("Is payment completed (y/n)")
        if pay == "y":
            print(f"Thank you {name}")
        else:
            print("do the payment ")
            store_manedment()
    final_price = total_discount-membarship_discount
    print(f"The final amount {final_price}")
    print("your order are")
    print(f"prodect name ---- portion ---- price ")
    for i in select_prodect:
        print(f"{store[i]["name"]}----{prtion}----{store[i]["price"]*prtion}")
    print(f"The total dicount is {discount+membarship_discount}")


store_manedment()
