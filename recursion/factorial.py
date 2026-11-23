def number(n):
    if n == 0:
        return 1

    return n*number(n-1)


n = int(input("Enter the number : "))
print(number(n))
