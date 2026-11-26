def My_decorater(func):
    def wrapper():
        print("before function call")
        func()
        print("after function call")
    return wrapper


@My_decorater
def gift():
    print("welcom decorater")


gift()
# print(My_decorater(gift))
# result = My_decorater(gift)
# print(result())
