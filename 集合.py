"""
集合元素不会重复
可直接用大括号创建集合
可使用set()从可迭代对象创建集合
创建空集合必须用set()
"""

set_num = set([1,1,2,3,4,5,6])
print(set_num)

for i in set_num:
    print(i)

print(7 in set_num)

set_num.add(7)  #添加
print(set_num)

set_num.update([8])  #update只能添加列表、元组、字典
print(set_num)

set_num.remove(1)  #不能移除没有的元素
print(set_num)

set_num.discard(2)  #移除没有的元素不报错
print(set_num)

set_num.pop()  #删除底层存储第一个元素
print(set_num)

set_numNew = {1,2,3,4}
set_result = set_num | set_numNew  # 并集
set_result = set_num.union(set_numNew)  # 第二种方法
print(set_result)

set_result = set_num & set_numNew  #交集
set_result = set_num.intersection(set_numNew)  # 第二种方法
print(set_result)

# 差集，在第一个集合但不在第二个集合的元素组成的集合
set_result = set_num - set_numNew  # 差集
set_result = set_num.difference(set_numNew)  # 第二种方法
print(set_result)

# 对称差集，两个集合中不重复的元素组成的集合
set_result = set_num ^ set_numNew  # 对称差集
set_result = set_num.symmetric_difference(set_numNew)  # 第二种方法
print(set_result)


set_num.difference_update(set_numNew)
print("差集：",set_num)
print(set_num)
print(set_numNew)
print(set_numNew.issubset(set_num))  # 判断set_numNew是否是set_num的子集
print(set_num.issuperset(set_numNew))  # 判断set_num是否包含set_numNew所有元素
print(set_num.isdisjoint(set_numNew))  # 判断两集合是否有重复元素，true为没有重复元素

a = {1,2,3,4,5}
b = {4,5,6,7,8}

def set_state(a:set,b:set):  # 两个参数,a: set 里的 : set 是类型提示,告诉别人"这里应该传集合"。但它不强制,传个列表进来也不会报错,只是个"建议"。
    if(a.issubset(b)):
        print("子集")
    elif(a.issuperset(b)):
        print("超集")
    elif(a.isdisjoint(b)):
        print("互斥")
    else:
        print("存在相同元素")
set_state(a,b)                    
