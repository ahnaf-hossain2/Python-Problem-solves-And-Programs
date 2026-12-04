from pathlib import Path

folder = Path(__file__).parent # This takes my folder path
file_path = folder / "input.txt" # this merges my path

with open(file_path, "r") as file:
    first_line = file.readline().strip() # used strip because readline gives a \n while using split
    # I can use split() to get that first line as a list
    vertex_edge = first_line.split()

    matrix = []
    vertex = int(vertex_edge[0])
    edge = int(vertex_edge[1])

    def createMatrix(vertex):
        for i in range(vertex):
            row = []
            for j in range(vertex):
                row.append(0)
            matrix.append(row)

    createMatrix(vertex)

    for i in range(0, edge):
        u_v = file.readline().strip()
        edges = u_v.split()
        matrix[int(edges[0])][int(edges[1])] = 1

for i in range(vertex):
    print(matrix[i])
