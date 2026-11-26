# 29. Check whether a number contains zero.

num = int(input("num : "))
count = 0
while num > 0:
    rem = num % 10
    if rem == 0:
        count += 1
    num //= 10
if count > 0:
    print("number if having zero ")
else:
    print("number do not have the zero ")
