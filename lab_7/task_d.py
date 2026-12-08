from sys import stdin
import heapq

num_cities = int(stdin.readline())
prices = list(map(int, stdin.readline().split()))

start = 1
end = num_cities

num_roads = int(stdin.readline())
graph = {i : dict() for i in range(1, num_cities + 1)}

for _ in range(num_roads):
    ind_from, ind_to = map(int, stdin.readline().split())
    graph[ind_from][ind_to] = prices[ind_from - 1]
    graph[ind_to][ind_from] = prices[ind_to - 1]

dist = {city : float("inf") for city in graph}
dist[start] = 0
heap = []
heapq.heappush(heap, (0, start))

while heap:
    cur_dist, cur_city = heapq.heappop(heap)

    if cur_city == end:
        break

    if cur_dist > dist[cur_city]:
        continue

    for close_city, close_dist in graph[cur_city].items():
        new_dist = cur_dist + close_dist

        if new_dist < dist[close_city]:
            dist[close_city] = new_dist
            heapq.heappush(heap, (new_dist, close_city))

if dist[end] == float("inf"):
    print(-1)
else:
    print(dist[end])