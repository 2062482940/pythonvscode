# filter：过滤(判断函数, 可迭代对象)

numbers = [1,2,3,4,5,6,7,8,9]

def func(x):
    return x % 2 == 0  # 偶数

even_numbers = filter(func,numbers)
print(list(even_numbers))  # 返回的是迭代器，需要用list转换

print(list(filter(lambda x : x % 2 !=0,numbers))) # 奇数