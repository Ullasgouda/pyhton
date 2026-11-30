# 17. List of lists (matrix) — Given a 3x3 matrix (list of lists), print its transpose.
mat = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
maxt = []
for i in range(3):
    for j in range(3):
        s = mat[i][j]
        maxt.append(s)
    print()
print(maxt)
