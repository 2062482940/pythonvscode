from functools import partial

def power(base,exponent):
    return base**exponent
# 创建偏函数
square = partial(power,exponent = 2)

print(square(10))