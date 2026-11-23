# 12.Sort a list — Sort a list of numbers in ascending and descending order.
ls = [9, 1, 5, 3, 8, 2, 7, 4, 6]

for i in range(len(ls)):
    for j in range(len(ls)-1-i):
        if ls[j] > ls[j+1]:
            ls[j], ls[j+1] = ls[j+1], ls[j]

print(ls)
