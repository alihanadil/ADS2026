import heapq
n = int(input())
INF = float('inf')
c = []
for i in range(n):
    c.append(tuple(map(int, input().split())))
def dijk(lst, n):
    dist = [INF for _ in range(n)]
    dist[0] = 0
    pq = []
    heapq.heappush(pq, (0, 0))
    while pq:
        w, v = heapq.heappop(pq)
        if w > dist[v]:
            continue 
        x, y = lst[v]
        for nv in range(n):
            nx, ny = lst[nv]
            nw = abs(x - nx) + abs(y - ny)
            if max(w, nw) < dist[nv]:
                dist[nv] = max(w, nw)
                heapq.heappush(pq, (dist[nv], nv))
    return dist[n - 1]
print(dijk(c, n))