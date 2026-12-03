# No of vertex,vertex=6
# No of edges, edges=9
'''
6 9
0 1
0 2
1 2
1 3
2 3
3 4
4 0
4 1
4 5
'''


graph = [
    [0,1,1,0,0,0],
    [0,0,1,1,0,0],
    [0,0,0,1,0,0],
    [0,0,0,0,1,0],
    [1,1,0,1,0,1],
    [0,0,0,0,0,0]
]

def printMatrix(graph):
    for row in graph:
        print(row)

def countEdges(graph):
    edge = 0
    for row in graph:
        for col in range(len(graph)):
            if row[col] == 1:
                edge = edge + 1
    return edge

def countOutDegree(vertex):
    outDegree = 0
    for col in range(len(graph)):
        if graph[vertex][col] == 1:
            outDegree += 1
    return outDegree

def countInDegree(vertex):
    inDegree = 0
    for row in range(len(graph)):
        if graph[row][vertex] == 1:
            inDegree += 1
    return inDegree

printMatrix(graph)
print(f"Total edge: {countEdges(graph)}")
print(f"Out degree of 4: {countOutDegree(4)}")
print(f"In degree of 4: {countInDegree(4)}")
