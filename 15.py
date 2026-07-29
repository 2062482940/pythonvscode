a = 10
b = 100
max = a if a > b else b  # 三元运算符
print(max)
min = a if a < b else b
print(min)

c = 50
temp = a if a > b else b
max = temp if temp > c else c
print(max)

min = (a if a < b else b) if (a if a < b else b) < c else c
print(min)

"""
运算优先级：
算数运算符>位运算符>比较运算符>逻辑运算符>赋值运算符
"""

result = 10 + 3 ** ( 2 * 2)
print(result)

print(True and False)