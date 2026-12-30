# A university wants to verify whether it is possible for a student to complete all courses in the correct sequence.
# You are given a list of courses and their prerequisites. For example, ("Algorithms", "Programming") means that Programming must be completed before Algorithms.


from collections import defaultdict, deque

courses = [
    "Programming", "Data Structures", "Algorithms",
    "Databases", "Operating Systems", "Networks",
    "Machine Learning", "AI"
]

prerequisites = [
    ("Data Structures", "Programming"),
    ("Algorithms", "Data Structures"),
    ("Databases", "Programming"),
    ("Operating Systems", "Data Structures"),
    ("Networks", "Operating Systems"),
    ("Machine Learning", "Algorithms"),
    ("AI", "Machine Learning")
]

def build_graph(courses, prereqs):
    """Edge u -> v means 'u must come before v'."""
    g = defaultdict(list)
    for c in courses:
        g[c] = []
    for course, pre in prereqs:
        g[pre].append(course)
    return g

# Topological Sort (Kahn's algorithm) 
def topo_sort(g):
    indeg = {u: 0 for u in g}
    for u in g:
        for v in g[u]:
            indeg[v] += 1
    q = deque([u for u in g if indeg[u] == 0])
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in g[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    if len(order) != len(g):
        return None, "CYCLE DETECTED — topological order impossible"
    return order, "OK"

# Kosaraju SCC
def kosaraju(g):
    visited = set()
    order = []
    def dfs1(u):
        visited.add(u)
        for v in g[u]:
            if v not in visited:
                dfs1(v)
        order.append(u)

    for u in g:
        if u not in visited:
            dfs1(u)

    # transpose
    gt = defaultdict(list)
    for u in g:
        gt[u] = gt.get(u, [])
        for v in g[u]:
            gt[v].append(u)

    comp = {}
    cid = 0
    def dfs2(u):
        comp[u] = cid
        for v in gt[u]:
            if v not in comp:
                dfs2(v)

    for u in reversed(order):
        if u not in comp:
            dfs2(u)
            cid += 1

    groups = defaultdict(list)
    for u, c in comp.items():
        groups[c].append(u)
    return list(groups.values())

g = build_graph(courses, prerequisites)
order, status = topo_sort(g)
print("Valid study sequence:", order)
print("Status:", status)

sccs = kosaraju(g)
print("SCCs (acyclic case):", sccs)

# Introduce a cycle
# New course "Advanced AI" depends on AI, and AI is made to depend on "Advanced AI"
courses2 = courses + ["Advanced AI"]
prereqs2 = prerequisites + [
    ("Advanced AI", "AI"), 
    ("AI", "Advanced AI"),
]
g2 = build_graph(courses2, prereqs2)
order2, status2 = topo_sort(g2)
print("\nAfter adding cycle:")
print("Topo order:", order2)
print("Status:", status2)
print("SCCs:", kosaraju(g2))