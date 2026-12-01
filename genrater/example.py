# def ret():
#     return "Hello, World!"


# def yel():
#     yield "Hello, World!"
#     yield "Hello, Again!"
#     yield "Hello, Once More!"


# print(
#     ret()
# )
# res = yel()
# print(next(res))
# print((yel()))
# print((res))
def ret():
    yield 10
    yield 20
    yield 30
    yield 40
    yield 50
    yield 60
    yield 70
    yield 80
    yield 90
    yield 100


for i in ret():
    print(i)
