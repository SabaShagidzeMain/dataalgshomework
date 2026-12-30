# Task 2 practical: Max flow (Edmonds-Karp / Ford-Fulkerson),
# min cut, critical edges, and bipartite matching — all in one file.

from collections import defaultdict, deque
import math

#  NETWORK
NET = {
    's': {'p': 8, 'q': 6},
    'p': {'q': 3, 'r': 4, 'u': 2},
    'q': {'u': 7},
    'r': {'t': 6},
    'u': {'r': 3, 't': 5},
    't': {}
}

#  FORD-FULKERSON / EDMONDS-KARP
def _build_residual(net):
    """Residual capacity dict-of-dicts: forward caps + zero reverse edges."""
    res = defaultdict(lambda: defaultdict(int))
    for u, nbrs in net.items():
        res[u]                      # ensure u exists even if it has no out-edges
        for v, c in nbrs.items():
            res[u][v] += c
            res[v][u] += 0          # reverse edge starts with 0 capacity
    return res


def _edmonds_karp(net, s, t):
    """Core Edmonds-Karp. Returns (residual, total_flow)."""
    res = _build_residual(net)
    total = 0

    while True:
        # BFS to find shortest augmenting path
        parent = {s: None}
        q = deque([s])
        while q and t not in parent:
            u = q.popleft()
            for v, c in res[u].items():
                if v not in parent and c > 0:
                    parent[v] = u
                    q.append(v)
        if t not in parent:
            break

        # bottleneck = min residual capacity along the path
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
            res[v][u] += f
            v = u
        total += f

    return res, total


def max_flow(net, s, t):
    """Returns (flow_dict, max_value) where flow_dict[u][v] = actual flow."""
    res, total = _edmonds_karp(net, s, t)
    flow = defaultdict(dict)
    for u, nbrs in net.items():
        for v, c in nbrs.items():
            flow[u][v] = c - res[u][v]
    return flow, total


def min_cut(net, s, t):
    """Returns (cut_capacity, S_set, T_set).
    S = nodes reachable from s in the final residual graph."""
    res, _ = _edmonds_karp(net, s, t)

    reachable = {s}
    q = deque([s])
    while q:
        u = q.popleft()
        for v, c in res[u].items():
            if c > 0 and v not in reachable:
                reachable.add(v)
                q.append(v)

    nodes = set(net.keys()) | {v for u in net for v in net[u]}
    S = reachable
    T = nodes - reachable

    # capacity of cut = sum of original capacities from S to T
    cap = 0
    for u in S:
        if u in net:
            for v, c in net[u].items():
                if v in T:
                    cap += c
    return cap, S, T


def critical_edges(net, s, t):
    """Edges whose capacity +1 increases the maximum flow."""
    _, base = max_flow(net, s, t)       
    crit = []
    for u in net:
        for v in net[u]:
            net2 = {k: dict(d) for k, d in net.items()}
            net2[u][v] += 1
            _, new_val = max_flow(net2, s, t)  
            if new_val > base:
                crit.append((u, v))
    return crit

#  BIPARTITE MATCHING (Kuhn's augmenting-path algorithm)
def max_matching(graph):
    """graph: dict left_node -> list of right_nodes.
    Returns dict left_node -> right_node for a maximum matching."""
    match_right = {}               # right -> left

    def try_match(u, visited):
        for v in graph.get(u, []):
            if v in visited:
                continue
            visited.add(v)
            if v not in match_right or try_match(match_right[v], visited):
                match_right[v] = u
                return True
        return False

    for u in graph:
        try_match(u, set())

    # invert: left -> right
    return {u: v for v, u in match_right.items()}

#  TASK 1 — Max flow via augmenting paths
def task1():
    print("=" * 60)
    print("TASK 1: Augmenting paths -> max flow")
    print("=" * 60)

    # Hand-traced shortest augmenting paths:
    #  1) s->p->r->t        bottleneck 4
    #  2) s->q->u->t        bottleneck 2
    #  3) s->p->q->u->t     bottleneck 3
    #  4) s->p->u->t        bottleneck 2
    #  total = 4 + 2 + 3 + 2 = 11
    paths = [
        (['s', 'p', 'r', 't'], 4),
        (['s', 'q', 'u', 't'], 2),
        (['s', 'p', 'q', 'u', 't'], 3),
        (['s', 'p', 'u', 't'], 2),
    ]
    for path, f in paths:
        print(f"  augment {' -> '.join(path)}  (+{f})")
    print("  sum =", sum(f for _, f in paths))

    flow, value = max_flow(NET, 's', 't')
    print("\n  max_flow() result:", value)
    print("  flow on each edge:")
    for u in flow:
        for v, f in flow[u].items():
            if f > 0:
                print(f"    {u} -> {v} : {f}")
    return value

#  TASK 2 — Minimum cut
def task2():
    print("\n" + "=" * 60)
    print("TASK 2: Minimum cut")
    print("=" * 60)

    cap, S, T = min_cut(NET, 's', 't')
    print("  min-cut capacity:", cap)
    print("  S (source side):", sorted(S))
    print("  T (sink side):  ", sorted(T))

    # show crossing edges
    print("  crossing edges:")
    for u in S:
        if u in NET:
            for v, c in NET[u].items():
                if v in T:
                    print(f"    {u} -> {v} : capacity {c}")
    return cap

#  TASK 3 — Critical edges
def task3():
    print("\n" + "=" * 60)
    print("TASK 3: Critical edges (capacity +1 -> flow +1)")
    print("=" * 60)

    crit = critical_edges(NET, 's', 't')
    print("  critical edges:", crit)
    return crit

#  TASK 4 — Bipartite matching
def task4():
    print("\n" + "=" * 60)
    print("TASK 4: Maximum bipartite matching")
    print("=" * 60)

    workers = {
        'W1': ['J1', 'J2'],
        'W2': ['J1'],
        'W3': ['J2', 'J3', 'J4'],
        'W4': ['J3'],
    }
    m = max_matching(workers)
    print("  matching:", m)
    print("  size:", len(m))
    return m

#  MAIN
if __name__ == "__main__":
    v1 = task1()
    v2 = task2()
    v3 = task3()
    m4 = task4()

    print("\n" + "=" * 60)
    print("VERIFICATION")
    print("=" * 60)
    assert v1 == 11, f"expected flow 11, got {v1}"
    assert v2 == 11, f"expected cut 11, got {v2}"
    assert set(v3) == {('r', 't'), ('u', 't')}, f"unexpected critical edges {v3}"
    assert len(m4) == 4, f"expected matching size 4, got {len(m4)}"
    assert m4 == {'W1': 'J2', 'W2': 'J1', 'W3': 'J4', 'W4': 'J3'}, m4
    print("ALL CHECKS PASSED ✓")