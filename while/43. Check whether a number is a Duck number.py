# 43. Check whether a number is a Duck number.
n = int(input("Enter the number : "))
if n == 0:
    print("It is a Duck number.")
else:
    while n > 0:
        if n % 10 == 0:
            print("It is a Duck number.")
            break
        n //= 10
    else:
        print("It is not a Duck number.")
