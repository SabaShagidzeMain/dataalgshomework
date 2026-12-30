# Optimal City Infrastructure and Emergency Resource Distribution
# A city wants to connect 10 districts with an optimal cable network and then determine how many tons of humanitarian cargo can be transported from warehouses to affected zones.


import heapq, math
from collections import defaultdict, deque

cable_edges = [
    ("A", "B", 4), ("A", "C", 3), ("B", "C", 2), ("B", "D", 5), ("C", "D", 7),
    ("C", "E", 8), ("D", "E", 6), ("D", "F", 4), ("E", "F", 3), ("E", "G", 5),
    ("F", "G", 2), ("F", "H", 6), ("G", "I", 4), ("H", "I", 3), ("H", "J", 5),
    ("I", "J", 2)
]

# Prim
def prim(edges):
    adj = defaultdict(list)
    nodes = set()
    for u, v, w in edges:
        adj[u].append((v, w)); adj[v].append((u, w))
        nodes.add(u); nodes.add(v)
    start = next(iter(nodes))
    in_tree = {start}
    mst = []
    total = 0
    while len(in_tree) < len(nodes):
        best = None
        for u in in_tree:
            for v, w in adj[u]:
                if v not in in_tree:
                    if best is None or w < best[0]:
                        best = (w, u, v)
        if best is None:
            break
        w, u, v = best
        mst.append((u, v, w))
        total += w
        in_tree.add(v)
    return mst, total

# Kruskal 
class DSU:
    def __init__(self, n):
        self.p = {i: i for i in n}
    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x
    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb: return False
        self.p[ra] = rb
        return True

def kruskal(edges):
    nodes = set()
    for u, v, _ in edges:
        nodes.add(u); nodes.add(v)
    dsu = DSU(nodes)
    mst = []
    total = 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if dsu.union(u, v):
            mst.append((u, v, w))
            total += w
    return mst, total

mst_p, tot_p = prim(cable_edges)
mst_k, tot_k = kruskal(cable_edges)
print("Prim edges:", mst_p, "total:", tot_p)
print("Kruskal edges:", mst_k, "total:", tot_k)

# Flow network 
# Give each road a capacity; add SuperSource -> warehouses, demand nodes -> SuperSink
flow_edges = [
    ("SuperSource", "A", 12), ("SuperSource", "B", 8),
    ("A", "B", 6), ("A", "C", 6), ("B", "C", 4), ("B", "D", 8),
    ("C", "D", 6), ("C", "E", 5), ("D", "E", 4), ("D", "F", 7),
    ("E", "F", 5), ("E", "G", 4), ("F", "G", 6), ("F", "H", 5),
    ("G", "I", 5), ("H", "I", 4), ("H", "J", 6), ("I", "J", 7),
    ("G", "SuperSink", 6), ("H", "SuperSink", 6), ("I", "SuperSink", 7),
    ("J", "SuperSink", 8)
]

def build_flow_network(edges):
    cap = defaultdict(lambda: defaultdict(int))
    for u, v, c in edges:
        cap[u][v] += c
    nodes = set()
    for u, v, _ in edges:
        nodes.add(u); nodes.add(v)
    return cap, nodes

def _build_residual(cap, nodes):
    """Build a residual dict with an entry for EVERY node (including sinks)."""
    res = {n: {} for n in nodes}
    for u in cap:
        for v, c in cap[u].items():
            res.setdefault(u, {})[v] = res.get(u, {}).get(v, 0) + c
    return res

def ford_fulkerson(cap, s, t):
    # DFS-based augmenting paths
    nodes = set(cap.keys())
    for u in cap:
        for v in cap[u]:
            nodes.add(v)
    res = _build_residual(cap, nodes)
    total = 0
    paths = 0

    def dfs(u, t, visited, f):
        if u == t:
            return f
        visited.add(u)
        for v in list(res.get(u, {})):
            if v not in visited and res[u][v] > 0:
                pushed = dfs(v, t, visited, min(f, res[u][v]))
                if pushed > 0:
                    res[u][v] -= pushed
                    res[v][u] = res[v].get(u, 0) + pushed
                    return pushed
        return 0

    while True:
        pushed = dfs(s, t, set(), math.inf)
        if pushed == 0:
            break
        total += pushed
        paths += 1
    return total, paths

def edmonds_karp(cap, s, t):
    nodes = set(cap.keys())
    for u in cap:
        for v in cap[u]:
            nodes.add(v)
    res = _build_residual(cap, nodes)
    total = 0
    paths = 0

    while True:
        parent = {s: None}
        q = deque([s])
        while q and t not in parent:
            u = q.popleft()
            for v in res.get(u, {}):
                if v not in parent and res[u][v] > 0:
                    parent[v] = u
                    q.append(v)
        if t not in parent:
            break
        # bottleneck
        f = math.inf
        v = t
        while v != s:
            u = parent[v]
            f = min(f, res[u][v])
            v = u
        # augment
        v = t
        while v != s:
            u = parent[v]
            res[u][v] -= f
            res[v][u] = res[v].get(u, 0) + f
            v = u
        total += f
        paths += 1
    return total, paths

cap, nodes = build_flow_network(flow_edges)
ff_total, ff_paths = ford_fulkerson(cap, "SuperSource", "SuperSink")
ek_total, ek_paths = edmonds_karp(cap, "SuperSource", "SuperSink")
print("\nFord-Fulkerson max flow:", ff_total, "augmenting paths:", ff_paths)
print("Edmonds-Karp  max flow:", ek_total, "augmenting paths:", ek_paths)