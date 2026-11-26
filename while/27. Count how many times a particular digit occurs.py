# 27. Count how many times a particular digit occurs.
num = int(input("number : "))
value = int(input("value : "))
count = 0
while num > 0:
    rem = num % 10
    if rem == value:
        count += 1
    num //= 10
print(count)
