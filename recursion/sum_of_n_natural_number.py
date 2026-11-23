def sum_num(n):
    if n == 0:
        return 0
    return n + sum_num(n-1)


su = sum_num(10)
print(su)
