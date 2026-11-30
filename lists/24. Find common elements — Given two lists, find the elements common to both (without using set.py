# 24. Find common elements — Given two lists, find the elements common to both (without using set).
# 24. Find common elements — Given two lists, find the elements common to both (without using set).
ls = [1, 2, 3, 4, 5, 6, 7, 8, 9]
ls1 = [1, 1, 2, 22, 33, 55, 77, 88]
ls2 = []
for i in ls:
    for j in ls1:
        if i == j and i not in ls2:
            ls2.append(i)
print(ls2)
