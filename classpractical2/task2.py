# A courier in a city needs to find the fastest route from a warehouse to a client. Roads have different time costs; 
# some roads may even have negative changes (e.g., saving time by using an express corridor or a dedicated lane).

import heapq, math
from collections import defaultdict

roads = [
    ("Warehouse", "A", 4), ("Warehouse", "B", 2), ("A", "C", 3), ("B", "C", 1),
    ("B", "D", 6), ("C", "D", 2), ("D", "Client", 3), ("C", "Client", 7), ("A", "B", -1)
]

# Bellman-Ford
def bellman_ford(edges, source):
    nodes = set()
    for u, v, w in edges:
        nodes.add(u); nodes.add(v)
    dist = {n: math.inf for n in nodes}
    prev = {n: None for n in nodes}
    dist[source] = 0
    inspected_edges = 0

    for _ in range(len(nodes) - 1):
        updated = False
        for u, v, w in edges:
            inspected_edges += 1
            if dist[u] != math.inf and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                updated = True
        if not updated:
            break

    neg_cycle = False
    for u, v, w in edges:
        inspected_edges += 1
        if dist[u] != math.inf and dist[u] + w < dist[v]:
            neg_cycle = True
            break

    return dist, prev, neg_cycle, inspected_edges

def reconstruct(prev, target):
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    return path[::-1]

dist, prev, neg, bf_edges = bellman_ford(roads, "Warehouse")
print("Bellman-Ford dist:", dist["Client"])
print("Path:", reconstruct(prev, "Client"))
print("Negative cycle:", neg)
print("Edges inspected by BF:", bf_edges)

# A* with Euclidean heuristic
coords = {
    "Warehouse": (0, 0), "A": (2, 1), "B": (1, 2), "C": (3, 2),
    "D": (4, 3), "Client": (5, 4)
}

def euclid(a, b):
    return math.hypot(coords[a][0]-coords[b][0], coords[a][1]-coords[b][1])

def a_star(edges, start, goal, h):
    adj = defaultdict(list)
    for u, v, w in edges:
        adj[u].append((v, w))
    open_set = [(h(start), start)]
    g = {start: 0}
    parent = {start: None}
    closed = set()
    inspected_nodes = 0
    inspected_edges = 0

    while open_set:
        _, u = heapq.heappop(open_set)
        if u in closed:
            continue
        closed.add(u)
        inspected_nodes += 1
        if u == goal:
            break
        for v, w in adj[u]:
            inspected_edges += 1
            ng = g[u] + w
            if ng < g.get(v, math.inf):
                g[v] = ng
                parent[v] = u
                heapq.heappush(open_set, (ng + h(v), v))

    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent.get(cur)
    return g.get(goal), path[::-1], inspected_nodes, inspected_edges

cost, path, a_nodes, a_edges = a_star(roads, "Warehouse", "Client", euclid)
print("\nA* cost:", cost, "Path:", path)
print("Nodes inspected by A*:", a_nodes, "Edges inspected:", a_edges)