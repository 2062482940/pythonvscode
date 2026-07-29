from functools import singledispatch

@singledispatch                    # 注册为「单分派」函数
def show(value):                   # 默认版本：兜底用
    print(f"未知类型: {value}")

@show.register(int)                # 遇到 int → 走这个
def _(value):                      # _ 是占位名，函数名用不上
    print(f"整数: {value}")

@show.register(str)                # 遇到 str → 走这个
def _(value):
    print(f"字符串: {value}")

@show.register(list)               # 遇到 list → 走这个
def _(value):
    print(f"列表，有 {len(value)} 项")

show(6)