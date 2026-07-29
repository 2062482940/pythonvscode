# **表示幂运算
# int最多4300位数字

# 二进制
print(0b1010)
print(bin(10))

# 八进制
print(0o12)
print(oct(10))

# 十六进制
print(0xA)
print(hex(10))

# 1byte = 8bit,字节（byte）：计算机基本存储单元、位（bit）：最小存储单位
# sys.getsizeof()获取数据字节大小
import sys

num = 1
print(sys.getsizeof(num))
mum = 10**9
print(sys.getsizeof(num))