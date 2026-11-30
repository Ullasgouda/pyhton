# 14. Sum of even numbers — Given a list of numbers, print only the even ones.
ls = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
ls1 = []
sume = 0
for i in ls:
    if i % 2 == 0:
        ls1.append(i)

for i in ls1:
    sume += i
print(sume)
# print(sum(ls1))
