# 09. Check membership — Check if a given item exists in the list using in .
ls = [1, 2, 3, 4, 5, 6, 6, 7, 8, 8, 9, 10]
val = int(input("number: "))
ans = 0
for i in ls:
    if i == val:
        ans = 1
if ans == 1:
    print(f"its  present ")
else:
    print("not present ")
