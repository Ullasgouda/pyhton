# 40. Check whether a number is a Harshad number.
n = int(input("Enter the number : "))
sum = 0
a = n
while n > 0:
    rem = n % 10
    sum += rem
    n //= 10
reme = a % sum
if reme == 0:
    print("the answer is Harshad number")
else:
    print("the answer is not Harshad number")
