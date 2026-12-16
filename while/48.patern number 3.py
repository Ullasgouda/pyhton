# 48\. Print a right-aligned triangle:

# ```
# *
# **
# ***
# ****
# *****
# ```
i = 1
while i < 5:
    j = 0
    while j < i:
        print("*", end=" ")
        j += 1
    print()
    i += 1
