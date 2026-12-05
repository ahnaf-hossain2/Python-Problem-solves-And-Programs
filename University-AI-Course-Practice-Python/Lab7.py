from pathlib import Path

def createEmptyMatrix(n):
    m=[]
    for i in range(n):
        row=[]
        for j in range(n):
            row.append(0)
        m.append(row)
    return m

def printMatrix(G):
    for row in G:
        print(row)

folder = Path(__file__).parent
filepath = folder / "input.txt"

f=open(filepath,"r")
vertex_edge=f.readline()
v_e=vertex_edge.split(" ")
n=int(v_e[0])
m=int(v_e[1])

g1=createEmptyMatrix(n)
for i in range(m):
    edges=f.readline()
    u_v=edges.split(" ")
    u=int(u_v[0])
    v=int(u_v[1])
    g1[u][v]=1
    g1[v][u]=1

printMatrix(g1)
