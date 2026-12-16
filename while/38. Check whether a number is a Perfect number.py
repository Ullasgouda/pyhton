# 38. Check whether a number is a Perfect number.
a = int(input("Enter a number: "))
sum = 0
b = a
while a > 0:
    digit = a % 10
    sum += digit
    a //= 10
if sum == b:
    print("The number is a Perfect number.")
else:
    print("The number is not a Perfect number.")
