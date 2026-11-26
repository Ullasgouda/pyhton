# 28. Remove the last digit repeatedly and display each remaining number.
num = int(input("num : "))
while num >= 1:
    res = num//10
    print(res)
    num //= 10
