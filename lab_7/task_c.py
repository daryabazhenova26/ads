from sys import stdin
import heapq

n, start, end = map(int, stdin.readline().split())

graph = {i : dict() for i in range(1, n+1)}

for ver in range(1, n+1):
    row = list(map(int, stdin.readline().split()))

    for nei_i in range(n):
        if row[nei_i] >= 0:
            graph[ver][nei_i + 1] = row[nei_i]

dist_vers = {ver : float("inf") for ver in graph}
dist_vers[start] = 0

prev_ver = {ver : -1 for ver in graph}

heap = []
heapq.heappush(heap, (0, start))

while heap:
    cur_dist, cur_ver = heapq.heappop(heap)

    if cur_ver == end:
        break

    if cur_dist > dist_vers[cur_ver]:
        continue

    for neighbor, close_dist in graph[cur_ver].items():
        new_dist = cur_dist + close_dist

        if new_dist < dist_vers[neighbor]:
            dist_vers[neighbor] = new_dist
            prev_ver[neighbor] = cur_ver
            heapq.heappush(heap, (new_dist, neighbor))

if dist_vers[end] == float("inf"):
    print(-1)
else:
    cur_ver = end
    res_path = [cur_ver]

    while prev_ver[cur_ver] != -1:
        cur_ver = prev_ver[cur_ver]
        res_path.append(cur_ver)

    print(*res_path[::-1])