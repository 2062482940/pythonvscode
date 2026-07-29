games = ["原神","王者荣耀","和平精英","Counter-Strike","英雄联盟"]
print(games[2])
print(games[-1])

#  切片，依次为  起始：结束：步长
print(games[1::])

"""
append():在末尾添加元素
extend():添加列表
insert():在特定位置插入元素
"""
games.append("洛克王国")
games.extend(["开心消消乐","逃生2"])
games.insert(1,"刺客信条")
print(games)

"""
del:按索引删除列表元素
pop():删除并返回元素，不加索引默认最后一个元素
remove:删除第一个匹配的元素
clear:清空列表
"""
del games[1]
print(games.pop())
games.remove("开心消消乐")
games.clear()
print(games)

print(games + [1,2,3,4,5,6])
print(1 in games)  # 判断是否在列表中

list1 = [1,2,3,4,5,6,10,9,8,7]
print(sum(list1))
print(max(list1))
print(min(list1))

list1.sort()  #升序
print(list1)
list1.sort(reverse = True)  #降序
print(list1)
print(sorted(list1))  #不修改列表排序，升序
print(sorted(list1,reverse = True))  #不修改列表排序，降序

import random

data = [1, 2, 3, 4, 5]
random.shuffle(data)       # 直接把 data 里的顺序打乱
print(data)                # [3, 1, 5, 2, 4]（每次运行结果不同）

import random

data = [1, 2, 3, 4, 5]
new = random.sample(data, len(data))   # 从 data 里抽 len(data) 个
print(new)     # [4, 2, 5, 1, 3]
print(data)    # [1, 2, 3, 4, 5]  ← 原列表没变



list1.reverse()  #反转
print(list1)
print(list1[::-1])  #不修改列表排序，反转
