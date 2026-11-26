# 29. Generate all permutations of a string.
str = input("String : ")
fi = []
final = ''
for i in str:
    if i.isalpha():
        pass
    else:
        fi.append(i)
for i in fi:
    final += i
print(final)
