# 原始函数
def say_hello():
    print("HELLO!")

# 定义装饰函数
def my_decorator(func):
    def wrapper():
        print("ฅ՞••՞ฅ")
        func() # 执行原函数
        print("≽^•༚• ྀི≼")  

    return wrapper

# 手动应用装饰器
say_hello = my_decorator(say_hello)

say_hello()

@my_decorator
def cat():
    print("喵喵喵")

cat()    

