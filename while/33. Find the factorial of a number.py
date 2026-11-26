# 33. Find the factorial of a number.
num = int(input("num : "))
i = 0
totat = 1
while num > 0:

    totat = num * totat
    # print(totat)
    num -= 1
print(totat)
