from pathlib import Path
from collections import deque

folder = Path(__file__).parent
filePath = folder/"input.txt"

f = open(filePath, "r")
vertext_edge = f.readline()
v_e = vertext_edge.split()
vertex = int(v_e[0])
edge = int(v_e[1])

adjList = {}
for i in range(vertex):
    adjList[i] = []

for i in range(edge):
    edges = f.readline().split()
    currentNode = int(edges[0])
    destinationNode = int(edges[1])
    adjList[currentNode].append(destinationNode)

for i in range(vertex):
    print(f" {i} -> {adjList[i]}")

# DFS :

exporedSet = set()
travarsalOrderDFS = list()
def DFS(currentNode, adjList):
    exporedSet.add(currentNode)
    travarsalOrderDFS.append(currentNode)
    for neighbour in adjList[currentNode]:
        if neighbour not in exporedSet:
            DFS(neighbour, adjList)

# BFS :
frontier = deque()
frontier.append(0) # Starting node
visited = {0}
travarsalOrderBFS = [0]

while frontier:
    currentNode = frontier.popleft()
    for neighbour in adjList[currentNode]:
        if neighbour not in visited:
            visited.add(neighbour)
            travarsalOrderBFS.append(neighbour)
            frontier.append(neighbour)

DFS(0, adjList)
print(exporedSet)
print("DFS: ", end=" ")
for i in range(len(travarsalOrderDFS)):
    print(f"{travarsalOrderDFS[i]} -> ", end="")
print("")
print("BFS: ", end=" ")
for i in range(len(travarsalOrderDFS)):
    print(f"{travarsalOrderBFS[i]} -> ", end="")
