print(3.14)

print(.123)


# 科学计数法
a = 3.14e2
print(a)

a = 3.14e-2
print(a)

import sys

print(sys.float_info)

# float计算不精确
a = 9.9

b = 3

print(a/b)

# 使用decimal精确
from decimal import Decimal

a = Decimal('9.9')  # 通过加引号绕过float格式

b = Decimal('3')

print(a/b)
