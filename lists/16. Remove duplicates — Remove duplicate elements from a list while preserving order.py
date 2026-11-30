# 16. Remove duplicates — Remove duplicate elements from a list while preserving order.
name = (input("Name : "))
ls = []
fineal = ""
for i in name:
    if i in ls:
        pass
    else:
        ls.append(i)
for i in ls:
    fineal += i
print(fineal)
