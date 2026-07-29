def paopao_sort(a):
    n = len(a)
    for i in range(n-1):
        for j in range(n-1-i):
            if a[j] > a[j + 1]:
                tem = a[j]
                a[j] = a [j + 1]
                a[j + 1] = tem
    return a
a = [9,5,67,12,38,89,55,23,4,6,5,1,7,7]
print(paopao_sort(a))            
