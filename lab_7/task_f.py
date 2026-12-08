from sys import stdin

n, start, end = map(int, stdin.readline().split())
start -= 1
end -= 1

graph = [list(map(int, stdin.readline().split())) for _ in range(n)]

for middle in range(n):
    for a in range(n):
        for b in range(n):
            if (graph[a][middle] != -1) and (graph[middle][b] != -1):
                if graph[a][b] == -1:
                    graph[a][b] = graph[a][middle] + graph[middle][b]
                else:
                    if graph[a][b] > (graph[a][middle] + graph[middle][b]):
                        graph[a][b] = graph[a][middle] + graph[middle][b]

print(graph[start][end])