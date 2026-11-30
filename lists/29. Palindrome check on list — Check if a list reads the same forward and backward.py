# 29. Palindrome check on list — Check if a list reads the same forward and backward.
lis = [1, 2, 3, 4, 5, 6, 7, 8, 9]
lis[::1] = lis[::-1]
print(lis)
