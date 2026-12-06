n, m = map(int, input().split())
a = [[0] * n for _ in range(n)]
for _ in range(m):
    u, v = map(int, input().split())
    a[u-1][v-1] = a[v-1][u-1] = 1
t = 0 if a[0][n-1] else 1  
d = [-1] * n
d[0] = 0
q = [0]
for u in q:
    for v in range(n):
        if v != u and a[u][v] == t and d[v] < 0:
            d[v] = d[u] + 1
            q.append(v)
print(d[n-1])