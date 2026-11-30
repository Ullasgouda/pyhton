# 21. Filter with comprehension — Use list comprehension to extract all words longer than 4 letters from a list.
lis = ['ullas', 'ullasd', 'weh', 'dfgvb', 'ghyu']
lis1 = [i for i in lis if len(i) <= 4]
print(lis1)
