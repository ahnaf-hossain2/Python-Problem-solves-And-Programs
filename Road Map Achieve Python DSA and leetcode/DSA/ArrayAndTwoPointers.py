arr = [4, 8, 2, 9, 5]

# O(n)
for num in arr:
    print(num, end=" ")

print()

# O(n)
sum = 0
for index in range(len(arr)):
    sum = sum + arr[index]

# O(n)
largest = arr[0]
smallest = arr[0]
for index in range(len(arr)):
    if (arr[index] > largest):
        largest = arr[index]
    if (arr[index] < smallest):
        smallest = arr[index]


def findNum(num, arr):
    # O(n)
    for i in range(len(arr)):
        if arr[i] == num:
            return i
    return -1

# O(n)
for index in range(len(arr)):
    arr[index] = arr[index] * 2


# Extra qn: What is time and space complexity of this.
# Time is O(n) worst case.
# Space is O(1)
