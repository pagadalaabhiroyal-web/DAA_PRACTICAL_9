
# Prim's Algorithm in Python

INF = 9999999

# Number of vertices
V = 5

# Adjacency matrix
G = [
    [0, 2, 0, 6, 0],
    [2, 0, 3, 8, 5],
    [0, 3, 0, 0, 7],
    [6, 8, 0, 0, 9],
    [0, 5, 7, 9, 0]
]

selected = [False] * V
selected[0] = True

no_edge = 0
total_cost = 0

print("Edge : Weight")

while no_edge < V - 1:

    minimum = INF
    x = 0
    y = 0

    for i in range(V):
        if selected[i]:
            for j in range(V):
                if not selected[j] and G[i][j]:
                    if minimum > G[i][j]:
                        minimum = G[i][j]
                        x = i
                        y = j

    print(f"{x} - {y} : {G[x][y]}")

    total_cost += G[x][y]
    selected[y] = True
    no_edge += 1

print("Minimum Cost:", total_cost)
