# 39. Check whether a number is a Strong number.
a = int(input("Enter a number: "))
sum = 0
b = a
while a > 0:
    digit = a % 10
    fact = 1
    for i in range(1, digit+1):
        fact *= i
    sum += fact
    a //= 10
if sum == b:
    print("The number is a Strong number.")
else:
    print("The number is not a Strong number.")
