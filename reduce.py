from functools import reduce
# reduce(函数, 可迭代对象, 初始值)

numbers = [1,2,3,4,5]

def func(a,b):
    print(f"{a}+{b}={a+b}")
    return a + b

result = reduce(func,numbers)
print(result)

# 加入初始值
print(reduce(func,numbers,66))

# 用lambda
print(reduce(lambda x,y:x+y,numbers))

num = [8,4,3,5,7,5,15,2,45,55]
print(reduce(lambda x,y:x if x>y else y,num)) # 取最大值