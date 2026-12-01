def mul():
    for i in range(1, 6):
        yield i * 10


for i in mul():
    print(i)
