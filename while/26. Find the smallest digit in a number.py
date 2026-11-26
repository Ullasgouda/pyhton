# 26. Find the smallest digit in a number.
num = int(input("Enter the number: "))

num = abs(num)
small = 9

while num > 0:
    digit = num % 10

    if digit < small:
        small = digit

    num = num // 10

print("Smallest digit:", small)
