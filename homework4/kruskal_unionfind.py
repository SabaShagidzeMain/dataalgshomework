import math, collections, random

# Task 1
EDGES = [('A','B',7), ('A','C',3), ('B','C',12), ('B','D',2),
         ('C','D',9), ('C','E',6), ('D','E',11), ('D','F',4),
         ('E','F',13), ('E','G',1), ('F','G',10), ('F','H',8),
         ('G','H',14), ('G','I',5), ('H','I',15)]

class UnionFind:
    def __init__(self, items):
        self.parent = {x: x for x in items}
        self.rank = {x: 0 for x in items}

    def find(self, x):
        # recursive find with path compression
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False            # already same set
        # union by rank
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True
    
# Task 2
def kruskal(vertices, edges, stop=1):
    """Return (mst_edges, total_weight, uf) after `stop` components remain."""
    uf = UnionFind(vertices)
    mst = []
    total = 0
    components = len(vertices)

    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if components <= stop:
            break
        if uf.union(u, v):
            mst.append((u, v, w))
            total += w
            components -= 1

    return mst, total, uf

vertices = sorted({x for e in EDGES for x in e[:2]})
mst, total, _ = kruskal(vertices, EDGES, stop=1)

# Task 3

print("MST edges:", mst)
print("Total weight:", total)

edges2 = EDGES + [('J', 'K', 3)]
vertices2 = sorted({x for e in edges2 for x in e[:2]})

mst2, total2, uf2 = kruskal(vertices2, edges2, stop=1)
roots = {uf2.find(v) for v in vertices2}

print("MST edges:", mst2)
print("Total weight:", total2)
print("Number of trees:", len(roots))

# Task 4

def random_blobs(n=60, seed=2):
    import random
    rng = random.Random(seed)
    centers = [(0, 0), (12, 0), (6, 10)]
    pts = []
    for _ in range(n):
        cx, cy = rng.choice(centers)
        pts.append((rng.gauss(cx, 1.0), rng.gauss(cy, 1.0)))
    return pts

def complete_edges(points):
    edges = []
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            d = math.dist(points[i], points[j])
            edges.append((i, j, d))
    return edges

pts = random_blobs()
verts = list(range(len(pts)))
E = complete_edges(pts)

mst_c, total_c, uf_c = kruskal(verts, E, stop=3)

# cluster sizes
sizes = collections.Counter(uf_c.find(v) for v in verts)
print("Cluster sizes:", sorted(sizes.values(), reverse=True))

# spacing: lightest edge between distinct final clusters
spacing = min(
    (w for u, v, w in sorted(E, key=lambda e: e[2])
     if uf_c.find(u) != uf_c.find(v)),
    default=None
)
print("Spacing:", round(spacing, 2))

# Task 5

def prim_weight(points):
    """Prim's MST on a complete Euclidean graph, O(n^2)."""
    n = len(points)
    in_tree = [False] * n
    min_d = [math.inf] * n
    min_d[0] = 0.0
    total = 0.0
    for _ in range(n):
        u = min((i for i in range(n) if not in_tree[i]), key=lambda i: min_d[i])
        in_tree[u] = True
        total += min_d[u]
        ux, uy = points[u]
        for v in range(n):
            if not in_tree[v]:
                d = math.hypot(ux - points[v][0], uy - points[v][1])
                if d < min_d[v]:
                    min_d[v] = d
    return total

rng = random.Random(7)
pts1000 = [(rng.random() * 100, rng.random() * 100) for _ in range(1000)]

# Kruskal on complete graph of 1000 nodes
E1000 = complete_edges(pts1000)          # ~499,500 edges
_, w_kruskal, _ = kruskal(list(range(1000)), E1000, stop=1)
w_prim = prim_weight(pts1000)

print(f"Kruskal MST weight: {w_kruskal:.6f}")
print(f"Prim    MST weight: {w_prim:.6f}")
print("Equal weights:", abs(w_kruskal - w_prim) < 1e-6)