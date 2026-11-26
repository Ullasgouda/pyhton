# 32. Print all prime numbers between 1 and N.

num = int(input("num: "))

prim = []
n = 2

while n <= num:
    i = 1
    count = 0

    while i <= n:
        if n % i == 0:
            count += 1
        i += 1

    if count == 2:
        prim.append(n)

    n += 1

print(prim)
