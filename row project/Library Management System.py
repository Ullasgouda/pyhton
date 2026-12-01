# Library Management System
# Create a menu-driven library program:
# 1. Add Book
# 2. Display Books
# 3. Search Book
# 4. Issue Book
# 5. Return Book
# 6. Exit
from django.conf.locale import el


book = {}


def det():
    print(''' 1. Add Book
    2. Display Books
    3. Search Book
    4. Issue Book
    5. Return Book
    6. Exit''')


def Add_Book():
    no = int(input("Enter how many book u want to enter : "))
    for i in range(0, no):
        name = input("Enter the name of book : ")
        if name not in book:
            number = int(input("Enter the number of book : "))
            book[name] = [number, None, None]
            for k, y in book.items():
                print(k, "->", y[0])
        else:
            print("book is alrady present ")


def Display_Books():
    for k, y in book.items():
        print(k, "->", y[0])


def Search_Book():
    name = input("Enter the name of  the book u want to search ")
    if name in book:
        print("Book is present ")
    else:
        print("book is not there ")


def Issue_Book():
    name = input("enter the book u want to take ")
    if name in book:
        date = (input("what is the date of today "))
        book[name][1] = date
        print(f"book is issuesed  at {book[name][1]}")
        book[name][0] = book[name][0]-1
        for k, y in book.items():
            print(k, "->", y[0], ",", y[1])
    else:
        print("The book is not there ")


def Return_Book():
    name = input("enter the book u are returning  ")
    if name in book:
        date = (input("what is the date of today "))
        book[name][2] = date
        print(f"book is returnd at {book[name][2]}")
        book[name][0] = book[name][0]+1
        for k, y in book.items():
            print(k, "->", y[0], ",", y[1], ",", y[2])
    else:
        if name not in book:
            number = 0
            book[name] = [number, None, None]

        date = (input("what is the date of today "))
        book[name][2] = date
        print(f"book is returnd at {book[name][2]}")
        book[name][0] = book[name][0]+1
        for k, y in book.items():
            print(k, "->", y[0], ",", y[2])


while True:
    det()
    choice = int(input("Enter your choice : "))
    if choice == 1:
        Add_Book()
    elif choice == 2:
        Display_Books()
    elif choice == 3:
        Search_Book()
    elif choice == 4:
        Issue_Book()
    elif choice == 5:
        Return_Book()
    else:
        exit()
