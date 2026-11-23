# f the three sides of a triangle are entered through the keyboard, write a
# program to check whether the triangle is valid or not. The triangle is valid
# if the sum of two sides is greater than the largest of the three sides.
side1 = int(input("Enter the side 1: "))
side2 = int(input("Enter the side 2: "))
side3 = int(input("Enter the side 3(largest side): "))
if (side1+side2) > side3:
    print("valid")
else:
    print("invalid")
