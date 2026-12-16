# 41. Check whether a number is a Neon number.
n = int(input("  Enter the number : "))
square = n ** 2
sum = 0
while square > 0:
    rem = square % 10
    sum += rem
    square //= 10
if sum == n:
    print("the answer is Neon number")
else:
    print("the answer is not Neon number")
