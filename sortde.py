"""
sorted(可迭代对象, key=None, reverse=False)
可迭代对象:要排的东西	列表、元组、字符串、字典等
key	:钥匙/依据	按什么规则排（可选）
reverse	:反转	False=从小到大(默认),True=从大到小
返回值	新列表	不改动原数据，返回一个排好的新列表
"""

numbers = [3,5,0,2,3,4]

print(sorted(numbers))
print(sorted(numbers,reverse=True))

data = [(4, "d"),(1, "a"), (2, "b"), (3, "c")]

def key(x):
    return x[0]

print(sorted(data,key=key))
print(sorted(data,key = lambda x:x[1]))    