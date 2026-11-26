# 28. Sort characters in a string alphabetically.
name = input("name : ")
final = []
fin = ""
for i in name:
    # new = ascii(i)
    final.append(i)
final.sort()
# print(final)
for i in final:
    fin += i
print(fin)
