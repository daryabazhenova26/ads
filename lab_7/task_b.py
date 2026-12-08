from sys import stdin
import heapq

INF = 2_009_000_999

def dijkstra(graph, start):

    n = len(graph)

    dist = [INF] * n
    dist[start] = 0

    heap = []
    heapq.heappush(heap, (0, start))

    while heap:
        cur_dist, cur_v = heapq.heappop(heap)

        if cur_dist > dist[cur_v]:
            continue

        for neighbor, nei_dist in graph[cur_v].items():
            new_dist = cur_dist + nei_dist

            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))

    return dist

num = int(stdin.readline())

for _ in range(num):
    n, m = map(int, stdin.readline().split())

    graph = {i : dict() for i in range(n)}

    for _ in range(m):
        ind_from, ind_to, dist = map(int, stdin.readline().split())
        graph[ind_from][ind_to] = dist
        graph[ind_to][ind_from] = dist

    start_ver = int(stdin.readline())

    print(*dijkstra(graph, start_ver))