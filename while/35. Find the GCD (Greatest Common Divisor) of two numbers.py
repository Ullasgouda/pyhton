# 35. Find the GCD (Greatest Common Divisor) of two numbers.
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
while b != 0:
    a, b = b, a % b
print("The GCD of the two numbers is:", a)
