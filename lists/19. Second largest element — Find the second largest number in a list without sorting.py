# 19. Second largest element — Find the second largest number in a list without sorting.
lis = [1, 2, 3, 4, 5, 6, 7, 8, 9]

largest = float('-inf')
second = float('-inf')

for i in lis:
    if i > largest:
        second = largest
        largest = i

    elif i > second and i != largest:
        second = i

print("Largest:", largest)
print("Second Largest:", second)
