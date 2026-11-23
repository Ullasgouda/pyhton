# 10. Slicing practice — Given a list of 10 numbers, print the first 3, last 3, and every alternate element.

ls = [1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 2, 3, 45, 5, 6, 7, 89, 9]
print(ls[:3])
print(ls[len(ls)-3:])
print(ls[::2])
