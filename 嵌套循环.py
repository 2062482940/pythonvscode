for i in range(1,10):
    for j in range(1,i + 1):
        print(f"{j}x{i}={j * i}",end="\t")
    print("\n")    


size = 8
for i in range(size):
    for j in range(size):
        if (i + j) % 2 == 0:
            print("🔸 ",end = "")
            continue
        print("🔹 ",end = "")
    print()    
num = int(input("输入"))
is_prime = True
for i in range(2 , num):
    if num % i == 0:
        is_prime = False
        break
if is_prime:    
    print("是质数")
else:
    print("不是")