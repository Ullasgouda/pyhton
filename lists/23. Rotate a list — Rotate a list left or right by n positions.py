# 23. Rotate a list — Rotate a list left or right by n positions.
ls = []
num = int(input("Enter the number : "))
for i in range(0, num):
    val = int(input(" what is the value : "))
    ls.append(val)
print(ls)
result = ls[::-1]

print(result)
