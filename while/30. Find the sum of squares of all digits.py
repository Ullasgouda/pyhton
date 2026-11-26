# 30. Find the sum of squares of all digits.
num = int(input("num : "))
total = 0
while num > 0:
    rem = num % 10
    total = total+rem**2

    num //= 10
print(total)
