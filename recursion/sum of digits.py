def sum_dig(n):

    if n == 0:
        return 0
    return 1+sum_dig(n // 10)


n = int(input("n: "))
if n == "0":
    print(1)
else:
    print(sum_dig(n))
