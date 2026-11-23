# 06. Find max/min — Find the largest and smallest number in a list without using built-in max()/min().
ls = [9, 1, 2, 3, 4, 11, 5, 6, 7, 8, 9]
maxe = ls[0]
mine = ls[0]
for i in ls:
    for j in ls:
        if i > maxe:
            maxe = i
        if i < mine:
            mine = i
print(maxe)
print(mine)
