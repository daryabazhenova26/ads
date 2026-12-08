from sys import stdin

n = int(stdin.readline())

graph = [list(map(int, stdin.readline().split())) for _ in range(n)]

for middle in range(n):
    for a in range(n):
        for b in range(n):
            if(graph[a][middle] == 1) and (graph[middle][b] == 1):
                graph[a][b] = 1

for i in range(n):
    print(*graph[i])