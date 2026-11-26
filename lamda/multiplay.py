# 5. Given [2, 3, 4, 5], multiply all numbers together to get a single product."""
from functools import reduce
nume = [2, 3, 4, 5]
num = reduce(lambda x, y: x+y, nume)
print(num)
