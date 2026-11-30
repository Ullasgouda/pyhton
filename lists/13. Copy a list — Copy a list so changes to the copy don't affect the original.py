# 13. Copy a list — Copy a list so changes to the copy don't affect the original
ls = [1, 2, 3, 4, 5, 6, 7, 8, 9,]
ls1 = []
for i in ls:
    ls1.append(i)
    ls1.append([10, 11, 12, 13, 14, 15])
print(ls)
print(ls1)
