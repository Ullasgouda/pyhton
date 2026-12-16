# 44. Check whether a number is an Automorphic number.
n = int(input("Enter the number : "))
square = n**2
leng = len(str(n))
while square > 0:
    rem = square % (10**leng)
    if rem == n:
        print("its automorphic number ")
    else:
        print("its not a automorphic number")
    break
