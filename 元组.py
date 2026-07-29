tup = (1,2,3,4,5,6)
print(type(tup))

# 创建单元素元组需要加逗号
tup1 = (1,)
print(type(tup1))

# 无符号对象，以逗号隔开，，默认为元组
tup2 = "6",1,2,3,5+9
print(type(tup2))

print(tup[0])
print(tup[-1])

# 元组元素不可修改，可以加
print(tup + tup1)

# 元组元素不可删除，但可以del删除整个元组
del tup1
# print(tup1)

# 元组可以for循环
for i in tup:
    print(i)

# 元组可以截取
print(tup[1:])    
print(tup[:3])
print(tup[::2])

print(len(tup))  #元素数量
print(tup.index(2))  #元素出现位置
