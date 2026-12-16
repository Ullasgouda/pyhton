# 37. Check whether a number is an Armstrong number.
a = int(input("Enter a number: "))
b = a
pow = len(str(a))
sum = 0
while a > 0:
    digit = a % 10
    sum += digit ** pow
    a //= 10
if b == sum:
    print("The number is an Armstrong number.")

else:
    print("The number is not an Armstrong number.")
