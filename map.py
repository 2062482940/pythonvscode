# map 翻译过来就是**「映射」**——把一个函数依次作用到每个元素上，批量处理。
"""
map : 映射、对应,内置函数，不用 import
第1个参数 : 函数,你要对每个元素做什么操作
第2个参数 : 可迭代对象,列表、元组、字符串等一堆东西
返回值 : map 对象,一个「加工后的流水线」，要看结果得套 list()
"""
def square(x):
    return x ** 2

numbers = [1,2,3,4,5,6]
squared = map(square,numbers)
print(list(squared))  # 结果为列表

# lambda写法
a = map(lambda x:x*9,numbers)
print(list(a))


# 清理字符串（去空格）
dirty_strings = ["        hello ","   world           ","      python"]
clean_strings = map(str.split,dirty_strings)
print(list(clean_strings))


# 将摄氏度转换为华氏温度
celsius = [0,10,20,30,40]
fahrenheit = map(lambda c : (9/5) * c + 32,celsius)
print(list(fahrenheit))