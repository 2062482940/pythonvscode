def my_for_each(func,items):
    for item in items:
        func(item)

def print_number(x):
    print(f"数字{x}")

def print_square(x):
    print(f"{x}的平方{x*x}")

numbers = [1,2,3,4,5,6,7,8,9]

print("打印所有数字")
my_for_each(print_number,numbers)

print("打印所有平方")
my_for_each(print_square,numbers)