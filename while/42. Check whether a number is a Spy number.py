# 42. Check whether a number is a Spy number.
n = int(input("Enter the number : "))
sum = 0
prodect = 1
while n > 0:
    rem = n % 10
    sum += rem
    prodect *= rem
    n //= 10
if sum == prodect:
    print("its a Spy number ")
else:
    print("its not a Spy number ")
