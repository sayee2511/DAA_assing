import heapq


# ---------- Union-Find for Kruskal ----------

class UnionFind:
    def _init_(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        # Path Compression
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rx = self.find(x)
        ry = self.find(y)

        if rx == ry:
            return False

        # Union by Rank
        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1

        return True


# ---------- Kruskal's Algorithm ----------

def kruskal(n, edges):
    edges.sort()

    uf = UnionFind(n)
    mst = []
    cost = 0

    for w, u, v in edges:
        if uf.union(u, v):
            mst.append((u, v, w))
            cost += w

            if len(mst) == n - 1:
                break

    return mst, cost


# ---------- Prim's Algorithm ----------

def prim(n, adj, start=0):
    visited = [False] * n
    pq = [(0, start, -1)]      # (weight, vertex, parent)

    mst = []
    cost = 0

    while pq:
        weight, u, parent = heapq.heappop(pq)

        if visited[u]:
            continue

        visited[u] = True
        cost += weight

        if parent != -1:
            mst.append((parent, u, weight))

        for v, w in adj.get(u, []):
            if not visited[v]:
                heapq.heappush(pq, (w, v, u))

    return mst, cost


# ---------- Graph Definition ----------

n = 7

edges = [
    (7, 0, 1),
    (5, 0, 3),
    (8, 1, 2),
    (9, 1, 3),
    (7, 1, 4),
    (5, 2, 4),
    (15, 3, 4),
    (6, 3, 5),
    (8, 4, 5),
    (9, 4, 6),
    (11, 5, 6)
]

# Build adjacency list
adj = {}

for w, u, v in edges:
    adj.setdefault(u, []).append((v, w))
    adj.setdefault(v, []).append((u, w))


# ---------- Run Algorithms ----------

k_mst, k_cost = kruskal(n, edges[:])
p_mst, p_cost = prim(n, adj)



