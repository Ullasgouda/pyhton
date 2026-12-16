# 36. Find the LCM (Least Common Multiple) of two numbers.
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
while b != 0:
    a, b = b, a % b
lcm = (a * b) // a
print("The LCM of the two numbers is:", lcm)
