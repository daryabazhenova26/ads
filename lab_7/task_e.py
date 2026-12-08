from sys import stdin 
import heapq

n = int(stdin.readline())

graph = {i : [] for i in range(1, n + 1)}

start, end = map(int, stdin.readline().split())
num_trips = int(stdin.readline())

for _ in range(num_trips):
    a, departure, b, arrive = map(int, stdin.readline().split())
    graph[a].append((b, departure, arrive))

time_to_vil = {vil : float("inf") for vil in graph}
time_to_vil[start] = 0
heap = []
heapq.heappush(heap, (0, start))

while heap:
    cur_time, cur_vil = heapq.heappop(heap)

    if cur_vil == end:
        break

    for neighbor, departure, arrive in graph[cur_vil]:
        if departure >= cur_time:
            new_time = arrive

            if new_time < time_to_vil[neighbor]:
                time_to_vil[neighbor] = new_time
                heapq.heappush(heap, (new_time, neighbor))

if time_to_vil[end] == float("inf"):
    print(-1)
else:
    print(time_to_vil[end])