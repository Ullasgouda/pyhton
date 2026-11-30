# 22. Merge and sort — Merge two sorted lists into a single sorted list without using sorted().
lis = [1, 2, 3, 4, 5, 6, 7, 8, 9]
lis1 = [34, 12, 89, 23, 34, 45, 56, 78, 89, 98]
lis2 = []
for i in lis:
    lis2.append(i)
for j in lis1:
    lis2.append(j)
lis2.sort()
print(lis2)
