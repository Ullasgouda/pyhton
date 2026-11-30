# """Contact Book
# Create a menu-driven contact management system:
# 1. Add Contact
# 2. Search Contact
# 3. Update Contact
# 4. Delete Contact
# 5. Display All Contacts
# 6. Exit
# Use a dictionary to store:
# Name → Phone Number

# Employee Management
phone_no = {}


def menu():
    print(''' 1. Add Contact
    2. Search Contact
    3. Update Contact
    4. Delete Contact
    5. Display All Contacts
    6. Exit''')


def add_contect():

    no = int(input("Enter how many contect u want to enter : "))
    for i in range(0, no):

        name = input("Enter the name : ")
        if name not in phone_no:
            number = int(input("Enter yoour number "))
            phone_no[name] = number
            print(phone_no)
        else:

            print("the number not found !")


def Search_contact():
    no = int(input("Enter the number u want to serach : "))
    if no in phone_no.values():
        print("Yes it's there ")

    else:
        print("No it's not there ")


def Update_Contact():
    no = (input("Enter the name  u want to update : "))
    print(phone_no)

    if no in phone_no.keys():
        no1 = int(input("Entre the number u wnat to change : "))

        phone_no[no] = no1
        print(phone_no)
    else:
        print("Number not found ")


def Delete_Contact():
    no = (input("Enter the person name  u wnat to delete"))
    if no in phone_no.keys():
        del phone_no[no]
        print(phone_no)
    else:
        print("phone number not found ")


def Display_All_Contacts():
    print(phone_no)


while (True):
    menu()
    num = int(input("Enter the no. u want to know : "))
    if (num == 1):
        add_contect()
    elif (num == 2):
        Search_contact()
    elif (num == 3):
        Update_Contact()
    elif (num == 4):
        Delete_Contact()
    elif (num == 5):
        Display_All_Contacts()
    else:
        exit()
