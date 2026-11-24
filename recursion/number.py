def diff(n):
    if n > 21:
        return -2*(21-n)
    else:
        return 21-n


print(diff(19))
print(diff(10))
print(diff(21))
print(diff(23))
