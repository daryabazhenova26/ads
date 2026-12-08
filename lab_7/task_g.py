from sys import stdin

n = int(stdin.readline())

graph = [list(map(int, stdin.readline().split())) for _ in range(n)]

for middle in range(n):
    for a in range(n):
        for b in range(n):
            if graph[a][b] > (graph[a][middle] + graph[middle][b]):
                graph[a][b] = graph[a][middle] + graph[middle][b]

flag_pos = True
pos_min = float("inf")

for a in range(n):
    for b in range(n):
        if a != b:
            if pos_min >= graph[a][b]:
                pos_min = graph[a][b]
        else:
            if graph[a][b] < 0:
                flag_pos = False
                break
    else:
        continue
    break

if flag_pos:
    print(pos_min)
else:
    print(-1)