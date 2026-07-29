# 不定长位置参数 *args
import functools


def print_num(*args):  # * 是一个"打包符"，把调用时传进来的所有参数收集起来，塞进一个元组。
    print(args)
    print(type(args))
print_num(1,2)    

# 不定长关键字参数 *kwargs
def print_num2(**kwargs):  # ** 是一个"打包符"，把调用时传进来的所有参数收集起来，塞进一个字典。
    print(kwargs)
    print(type(kwargs))
print_num2(name = "小明",age = 18) 



def multiply_num(x,y):
    return x*y
print(multiply_num(5,10))
# 匿名函数
multiply=lambda x,y:x*y
print(multiply(5,10))

def test_lambda(x,y,func):
    print(func(x,y))
test_lambda(5,10,lambda x,y:x+y)

l = list(filter(lambda n:n%2==1,range(1,10)))  # filter — 按条件筛选，True 留下，False 丢掉
print(l)

def counter():
    count=0
    def change_count():
        nonlocal count  # 修改外层变量
        count+=1
        return count
    return change_count
c=counter()
for c in range(8):
    print(c)

# 嵌套函数
def say_hello(func):
    @functools.wraps(func)
    def print_hello():
        print("hello")
        func()  #调用say_world() 函数，输出 world
    return print_hello
@say_hello  # 装饰函数，say_world = say_hello(say_world)
def say_world():
    print("world")
say_world()         
print(say_world.__name__)



def multiply_fun(x,n):#<-------
    if n==0:      #           |  到最后 multiply_fun(x,0)=1
        return 1  #------------
    return x*multiply_fun(x,n-1)
print(multiply_fun(2,3))
