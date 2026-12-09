# n = 1000
# count = 0
# while n > 1:
#     n //= 2
#     count+=1

# print(count)

# O(log n)

n = 1024
count = 0
for i in range(n):
    j = 1
    while j < n:
        j *= 2
        count += 1
        print(j)

print(count)

# O(n log n)
