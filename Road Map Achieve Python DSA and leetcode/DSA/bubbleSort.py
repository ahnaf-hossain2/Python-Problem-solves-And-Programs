num = [5,4,2,3,1]

for i in range(len(num)):
    for j in range(1, len(num)):
        if num[j-1] > num[j]:
            k = num[j-1]
            num[j-1] = num[j]
            num[j] = k


print(num)
