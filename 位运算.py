"""
& ——按位与运算符,类似and,对应位置都为1时为1
|——按位或运算符,类似or,对应位置有一个为1时为1
^——按位异或运算符,对应位置不同时为1,相同为0
"""

a = 3
b = 5
c = 10

print(f"{a}二进制:{bin(a)}")
print(f"{b}二进制:{bin(c)}")
print(f"{c}二进制:{bin(c)}")

print(a & b)
print(a & c)
print(b & c)

print(a | b)
print(a | c)
print(b | c)

print(a ^ b)
print(a ^ c)
print(b ^ c)

"""
<<、>>  
表示二进制像箭头方向移动指定的位数
空出来的位用0补充
相当于数字乘、除以2的n次方
"""

print(a << 1)
print(a >> 1)

print(c >> 1)
print(c >> 2)