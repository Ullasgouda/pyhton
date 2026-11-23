# 08. Count occurrences — Count how many times a given value appears in a list.
ls = [1, 2, 3, 4, 2, 3, 2, 32, 2, 3, 2, 4, 4, 4, 5, 6, 7, 6, 6, 6, 5, 5, 5]

for i in ls:
    count = 0
    for j in ls:
        if i == j:
            count += 1
    print("counts = ", count, "-->", "values =", i)
