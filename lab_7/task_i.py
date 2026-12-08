from sys import stdin

n, m = map(int, stdin.readline().split())

graph = [[float("inf") if i != j else 0 for j in range(n)]  for i in range(n)]

for _ in range(m):
    a, b, dist = map(int, stdin.readline().split())
    if graph[a-1][b-1] > dist:
        graph[a-1][b-1] = dist
        graph[b-1][a-1] = dist

for middle in range(n):
    for a in range(n):
        for b in range(n):
            if (graph[a][middle] != -1) and (graph[middle][b] != -1):
                if graph[a][b] == -1:
                    graph[a][b] = graph[a][middle] + graph[middle][b]
                elif graph[a][b] > (graph[a][middle] + graph[middle][b]):
                    graph[a][b] = graph[a][middle] + graph[middle][b]

max_dist = [(max(graph[i]), i + 1) for i in range(n)]

print(min(max_dist)[1])