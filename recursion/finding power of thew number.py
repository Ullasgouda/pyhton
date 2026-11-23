def power_n(n, m):
    if n == 0:
        return 1

    return m * power_n(n-1, m)


print(power_n(3, 5))
