# 31. Check whether a number is prime.
num = int(input("num : "))

while num > 0:
    count = 0
    rem = num % 10
    for i in range(1, num):
        if rem % i == 0:
            count += 1

    num //= 10
if count > 1:
    print("not a primenumber")
else:
    print("its a prime number ")
