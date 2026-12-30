# Real-Time Social Network Analytics System
# You need to create a social network analytics model that processes a large stream of user data, 
# identifies communities, generates recommendations, and detects suspicious activity.

import random, math, collections, concurrent.futures, heapq
from collections import defaultdict

random.seed(42)
ACTIONS = ["follow", "like", "comment", "share"]
users = [f"U{i}" for i in range(1000)]
hashtags = [f"#h{i}" for i in range(50)]

# ---------- Generate 10,000 interactions ----------
interactions = []
for _ in range(10000):
    a = random.choice(users)
    b = random.choice(users)
    act = random.choice(ACTIONS)
    ts = random.randint(0, 10**6)
    interactions.append((a, b, act, ts))

# ---------- 1. Directed graph ----------
g = defaultdict(set)
for a, b, act, ts in interactions:
    g[a].add(b)

# ---------- 2. Kosaraju SCC (same routine as Task 1) ----------
def kosaraju(g):
    visited, order = set(), []
    def dfs1(u):
        visited.add(u)
        for v in g[u]:
            if v not in visited: dfs1(v)
        order.append(u)
    for u in g:
        if u not in visited: dfs1(u)
    gt = defaultdict(set)
    for u in g:
        for v in g[u]:
            gt[v].add(u)
    comp, cid = {}, 0
    def dfs2(u):
        comp[u] = cid
        for v in gt[u]:
            if v not in comp: dfs2(v)
    for u in reversed(order):
        if u not in comp:
            dfs2(u); cid += 1
    groups = defaultdict(list)
    for u, c in comp.items(): groups[c].append(u)
    return list(groups.values())

sccs = kosaraju(g)
sccs_sorted = sorted(sccs, key=len, reverse=True)
print("Top 3 community sizes:", [len(c) for c in sccs_sorted[:3]])

# ---------- 3. Recommendation via Dijkstra (positive weights) ----------
# Weight = 1 / interaction_count for hop-based similarity
weighted = defaultdict(dict)
for a, b, act, ts in interactions:
    weighted[a][b] = weighted[a].get(b, 0) + 1

def dijkstra(g_w, src):
    dist = {src: 0}
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, math.inf): continue
        for v, w in g_w.get(u, {}).items():
            nd = d + 1.0 / w
            if nd < dist.get(v, math.inf):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist

def recommend(user, g_w, k=5):
    dist = dijkstra(g_w, user)
    ranked = sorted((v for v in dist if v != user), key=lambda v: dist[v])
    return ranked[:k]

print("Recommendations for U0:", recommend("U0", weighted))