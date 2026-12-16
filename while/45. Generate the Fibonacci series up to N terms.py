# 45. Generate the Fibonacci series up to N terms.
n = int(input(" enter the how many number : "))
i = 0
a = 0
b = 1
while i <= n:
    print(a, end=" ")
    c = a
    a = b
    b = a+c
    i += 1
