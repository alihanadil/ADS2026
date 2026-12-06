from collections import deque
n, m = map(int, input().split())
adj1 = [[False]*n for _ in range(n)]
adj2 = [[False]*n for _ in range(n)]
for _ in range(m):
    v, e = map(int, input().split())
    adj1[v - 1][e - 1] = True
    adj1[e - 1][v - 1] = True 
for v in range(n):
    for e in range(n):
        if not adj1[v][e] and not adj1[e][v] and e != v:
            adj2[v][e] = True
def short(adj, n):
    q = deque([0])
    visited = [False for _ in range(n)]
    visited[0] = True 
    dist = {0: 0}
    while q:
        node = q.popleft()
        for v in range(n):
            if adj[node][v] and not visited[v]:
                visited[v] = True 
                dist[v] = 1 + dist.get(node, 0)
                q.append(v)
    return dist.get(n - 1, -1)
d1 = short(adj1, n) 
d2 = short(adj2, n)
if d1 != -1 and d2 != -1:
    print(max(d1, d2))
else:
    print(-1)