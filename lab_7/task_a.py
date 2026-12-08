n, s, f = map(int, input().split())
s -= 1
f -= 1

# вводим граф (матрица смежности)
graph = [list(map(int, input().split())) for _ in range(n)]

visited = [False] * n
dist = [float('inf')] * n
dist[s] = 0

for _ in range(n):

    ind_min = -1

    # ищем ближайшую непосещённую вершину
    for i in range(n):
        if not visited[i] and (ind_min == -1 or dist[i] < dist[ind_min]):
            ind_min = i

    # проверяем, есть ли путь дальше
    if ind_min == -1 or dist[ind_min] == float('inf') or ind_min == f:
        break

    visited[ind_min] = True

    # проверяем соседние вершины
    for j in range(n):
        if graph[ind_min][j] != -1 and not visited[j]:
            new_dist = dist[ind_min] + graph[ind_min][j]

            if new_dist < dist[j]:
                dist[j] = new_dist

if dist[f] == float('inf'):
    print(-1)
else:
    print(dist[f])