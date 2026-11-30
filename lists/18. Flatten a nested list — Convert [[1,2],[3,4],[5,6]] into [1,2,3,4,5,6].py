# 18. Flatten a nested list — Convert [[1,2],[3,4],[5,6]] into [1,2,3,4,5,6].
mat = [
    [1, 2],
    [3, 4],
    [5, 6]
]
lis = []
for i in range(3):
    for j in range(2):
        lis.append(mat[i][j])
print(lis)
