"""
Python 编译函数时有个规则：
只要函数体里出现了对某个变量的赋值(=),
就把这个变量标记为"局部变量"。
"""
# 没闭包
count = 0

def counter():
    global count  # 不加报错
    count += 1
    return count

def another_counter():
    global count
    count += 1
    return count

print(counter())
print(counter())
print(counter())
print(another_counter())

# 闭包
def creat_counter():
    count1 = 0
    def counter():
        nonlocal count1  # 不加报错
        count1 += 1
        return count1
    return counter

a = creat_counter()
b = creat_counter()

print(a()) # 1
print(a()) # 2
print(a()) # 3
print(b()) # 1



# 记住并访问创建的环境变量
def create_cached_calculator():
    cache = {}  # 创建一个空字典，用来当缓存。键是输入 x，值是计算结果。

    def calculate(x):
        if x not in cache:
            result = x * x + 2 * x + 1
            cache[x] = result
            print(f"计算结果为{result}")
        else:
            print(f"从缓存获取结果为{cache[x]}")    
        return cache[x]
    return calculate
c = create_cached_calculator()   

c(2)
c(2)
