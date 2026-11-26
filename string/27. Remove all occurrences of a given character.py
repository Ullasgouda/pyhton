# 27. Remove all occurrences of a given character.
name = input("Nmae : ")
word = input("word : ")
final = ""
for i in name:
    if i != word:
        final += i
print(final)
