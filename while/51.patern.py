# 51\. Print the following pattern:

# ```
# 1
# 22
# 333
# 4444
# 55555
# ```
i = 0
while (i < 5):
    j = 0
    while (j <= i):
        print(i+1, end="")
        j += 1
    print()
    i += 1
