# If the three sides of a triangle are entered through the keyboard, write a
# program to check whether the triangle is isosceles, equilateral, scalene or
# right angled triangle.

a = int(input("Enter side 1: "))
b = int(input("Enter side 2: "))
c = int(input("Enter side 3: "))

if a <= 0 or b <= 0 or c <= 0:
    print("Invalid triangle")

elif a+b > c and a+c > b and b+c > a:

    if a == b == c:
        print("Equilateral triangle")

    elif a == b or b == c or a == c:
        print("Isosceles triangle")

    else:
        print("Scalene triangle")

    if (a*a + b*b == c*c or
        a*a + c*c == b*b or
            b*b + c*c == a*a):
        print("Right-angled triangle")

else:
    print("Invalid triangle")
