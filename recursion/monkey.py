def monkey(a, b):
    if a and b:
        return 1
    elif not a and not b:
        return 1
    else:
        return 0


print(monkey(1, 1))
print(monkey(0, 0))
print(monkey(0, 1))
print(monkey(1, 0))
