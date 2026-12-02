"""
stack = []

def enqueue(x):
    stack.append(x)

def dequeue():
    stack.pop()

enqueue(5)
enqueue(10)
enqueue(15)

for i in range(len(stack)):
    print(stack[i])
print(f"Old top{stack[-1]}")

dequeue()

print(f"New top{stack[-1]}")
print(stack)
"""
"""
from collections import deque
queue = deque([])

def enqueue(x):
    queue.append(x)

def dequeue():
    queue.popleft()

enqueue(5)
enqueue(10)
enqueue(15)

for i in range(len(queue)):
    print(queue[i])
print(f"Old front {queue[0]}")

dequeue()

print(f"New front{queue[0]}")
print(queue)
"""

"""
D = {
    "name" : "Ahnaf",
    404 : "Not found"
}


# items, keys, values (ways to access)


for i in D.keys():
    print(i)

for i in D.values():
    print(i)

for i in D.items():
    print(i)

D[404] = "Now it's found"

print(D)
"""


# Recursive function
"""
#Fibo

def Fibo(n):
    if n == 0 or n == 1:
        return n
    else:
        return Fibo(n-1) + Fibo(n-2)

print(Fibo(12))
"""
# Factorial

def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fact(n-1)

print(fact(4))
