"""
u v
0 1
0 2
1 2
1 3
2 3
3 4
4 0
4 1
4 5
"""

matrix = []

def createMatrix(vertex):
    for i in range(vertex):
        row = []
        for j in range(vertex):
            row.append(0)
        matrix.append(row)


vertex = int(input("Enter the number of vertex: "))
createMatrix(vertex)

for i in range(vertex):
    print(matrix[i])

edge = int(input("Enter the number of edges: "))

for i in range(edge):
    u = int(input("Enter u: "))
    v = int(input("Enter v: "))
    matrix[u][v] = 1

print("Final Matrix: ")

for i in range(vertex):
    print(matrix[i])
