from collections import deque

INF = float("inf")

# 1. GRID DP — minimum energy (right/down only, -1 = blocked)

def min_grid_energy(grid):
    n, m = len(grid), len(grid[0])
    if grid[0][0] == -1 or grid[n-1][m-1] == -1:
        return -1
    dp = [[INF] * m for _ in range(n)]
    dp[0][0] = grid[0][0]
    for i in range(n):
        for j in range(m):
            if grid[i][j] == -1:
                continue
            if i > 0 and dp[i-1][j] != INF:
                dp[i][j] = min(dp[i][j], dp[i-1][j] + grid[i][j])
            if j > 0 and dp[i][j-1] != INF:
                dp[i][j] = min(dp[i][j], dp[i][j-1] + grid[i][j])
    return -1 if dp[n-1][m-1] == INF else dp[n-1][m-1]


# 2. FIBONACCI DP — corridor ways (1 or 2 steps, blocked = 1)

def corridor_ways(blocked):
    n = len(blocked)
    if n == 0 or blocked[0] == 1:
        return 0
    dp = [0] * n
    dp[0] = 1
    if n > 1 and blocked[1] == 0:
        dp[1] = 1
    for i in range(2, n):
        if blocked[i] == 0:
            dp[i] = dp[i-1] + dp[i-2]
    return dp[n-1]


# 3. 0/1 KNAPSACK — max survival value

def knapsack(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]


# 4. BITMASK DP — TSP over K critical rooms + exit

def bitmask_route(start_cost, room_dist, exit_cost):
    k = len(start_cost)
    if k == 0:
        return 0, []
    if k == 1:
        return start_cost[0] + exit_cost[0], [0]

    full = 1 << k
    dp = [[INF] * k for _ in range(full)]
    parent = [[-1] * k for _ in range(full)]

    for i in range(k):
        dp[1 << i][i] = start_cost[i]

    for mask in range(full):
        for last in range(k):
            if dp[mask][last] == INF or not (mask & (1 << last)):
                continue
            for nxt in range(k):
                if mask & (1 << nxt):
                    continue
                nm = mask | (1 << nxt)
                cost = dp[mask][last] + room_dist[last][nxt]
                if cost < dp[nm][nxt]:
                    dp[nm][nxt] = cost
                    parent[nm][nxt] = last

    best, best_last = INF, -1
    for last in range(k):
        total = dp[full - 1][last] + exit_cost[last]
        if total < best:
            best, best_last = total, last

    # reconstruct order
    order, mask, cur = [], full - 1, best_last
    while cur != -1:
        order.append(cur)
        prev = parent[mask][cur]
        mask ^= (1 << cur)
        cur = prev
    order.reverse()
    return best, order


# 5. TREE DP — max-weight independent set on a tree

def tree_shutdown(tree, energy):
    n = len(tree)
    if n == 0:
        return 0

    def dfs(u, parent):
        incl, excl = energy[u], 0
        for v in tree[u]:
            if v == parent:
                continue
            ci, ce = dfs(v, u)
            incl += ce          # if u taken, child cannot be taken
            excl += max(ci, ce) # if u not taken, child free
        return incl, excl

    inc, exc = dfs(0, -1)
    return max(inc, exc)


# 6. LCS — longest common subsequence (returns the string)

def lcs(a, b):
    n, m = len(a), len(b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i-1] == b[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    # reconstruct
    res, i, j = [], n, m
    while i > 0 and j > 0:
        if a[i-1] == b[j-1]:
            res.append(a[i-1]); i -= 1; j -= 1
        elif dp[i-1][j] >= dp[i][j-1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(res))


# 7. N-QUEENS BACKTRACKING — count all solutions

def n_queens(q):
    count = 0
    cols = set()
    diag1 = set()   # r - c
    diag2 = set()   # r + c

    def backtrack(r):
        nonlocal count
        if r == q:
            count += 1
            return
        for c in range(q):
            if c in cols or (r - c) in diag1 or (r + c) in diag2:
                continue
            cols.add(c); diag1.add(r - c); diag2.add(r + c)
            backtrack(r + 1)
            cols.remove(c); diag1.remove(r - c); diag2.remove(r + c)

    backtrack(0)
    return count


# 8. SUBSET SUM BACKTRACKING — find one subset summing to T
#    Also tracks state-space tree stats (nodes explored, pruned)

def subset_sum(nums, target):
    n = len(nums)
    nums_sorted = sorted(enumerate(nums), key=lambda x: -x[1])
    order = [i for i, _ in nums_sorted]
    vals = [v for _, v in nums_sorted]

    # suffix sums for pruning
    suffix = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + vals[i]

    solution = []
    stats = {"nodes": 0, "pruned": 0}

    def backtrack(i, remaining, chosen):
        stats["nodes"] += 1
        if remaining == 0:
            solution.extend(chosen)
            return True
        if i == n or remaining < 0 or suffix[i] < remaining:
            stats["pruned"] += 1
            return False
        # include
        chosen.append(order[i])
        if backtrack(i + 1, remaining - vals[i], chosen):
            return True
        chosen.pop()
        # exclude
        if backtrack(i + 1, remaining, chosen):
            return True
        return False

    found = backtrack(0, target, [])
    if not found:
        return None, stats
    return sorted(solution), stats


# RUN ALL COMPONENTS

def solve_case(name, data):
    print(f"\n===== {name} =====")

    # 1. Grid DP
    g = min_grid_energy(data["mars_grid"])
    print(f"Minimum grid energy: {g}")

    # 2. Corridor
    cw = corridor_ways(data["corridor_blocked"])
    print(f"Corridor ways: {cw}")

    # 3. Knapsack
    kv = knapsack(data["weights"], data["values"], data["capacity"])
    print(f"Maximum survival value: {kv}")

    # 4. Bitmask TSP
    route_cost, order = bitmask_route(
        data["start_cost"], data["room_distance"], data["exit_cost"]
    )
    print(f"Minimum route energy: {route_cost}")
    print(f"Critical room visit order: {', '.join(map(str, order))}")

    # 5. Tree DP
    ts = tree_shutdown(data["energy_tree"], data["station_energy"])
    print(f"Maximum safe shutdown energy: {ts}")

    # 6. LCS
    sub = lcs(data["planned_commands"], data["executed_commands"])
    print(f'Longest common subsequence: "{sub}"' if sub else 'Longest common subsequence: ""')

    # 7. N-Queens
    nq = n_queens(data["queen_size"])
    print(f"N-Queens total solutions: {nq}")

    # 8. Subset Sum
    sol, stats = subset_sum(data["battery_energy"], data["target_energy"])
    if sol is None:
        print("No Subset Sum solution exists.")
    else:
        parts = " + ".join(str(data["battery_energy"][i]) for i in sol)
        print(f"Subset Sum solution: {parts} = {data['target_energy']}")

    # 9. State-space tree stats
    print(f"State-space tree: nodes explored = {stats['nodes']}, pruned = {stats['pruned']}")


# Test cases
test1 = {
    "mars_grid": [[1, 2, 3], [4, -1, 2], [1, 1, 1]],
    "corridor_blocked": [0, 0, 1, 0, 0],
    "weights": [2, 3, 4],
    "values": [4, 5, 10],
    "capacity": 6,
    "start_cost": [2, 5, 3],
    "room_distance": [[0, 4, 2], [4, 0, 1], [2, 1, 0]],
    "exit_cost": [4, 2, 3],
    "energy_tree": [[1, 2], [0, 3], [0, 4], [1], [2]],
    "station_energy": [5, 10, 6, 4, 8],
    "planned_commands": "ABCBDAB",
    "executed_commands": "BDCABA",
    "queen_size": 4,
    "battery_energy": [3, 5, 8, 10],
    "target_energy": 13,
}

test2 = {
    "mars_grid": [[1, -1], [-1, 1]],
    "corridor_blocked": [1, 0, 0],
    "weights": [2, 4, 6],
    "values": [5, 10, 15],
    "capacity": 0,
    "start_cost": [7],
    "room_distance": [[0]],
    "exit_cost": [3],
    "energy_tree": [[]],
    "station_energy": [25],
    "planned_commands": "ABC",
    "executed_commands": "XYZ",
    "queen_size": 3,
    "battery_energy": [4, 6, 8],
    "target_energy": 5,
}

test3 = {
    "mars_grid": [
        [2, 3, 1, 4, 2],
        [1, -1, 2, 1, 3],
        [4, 2, 1, -1, 2],
        [3, 1, 2, 2, 1],
    ],
    "corridor_blocked": [0, 0, 0, 1, 0, 0, 0, 0],
    "weights": [3, 4, 5, 6, 2],
    "values": [8, 10, 15, 18, 6],
    "capacity": 10,
    "start_cost": [4, 6, 8, 5],
    "room_distance": [
        [0, 3, 6, 4],
        [3, 0, 5, 2],
        [6, 5, 0, 3],
        [4, 2, 3, 0],
    ],
    "exit_cost": [5, 2, 7, 4],
    "energy_tree": [[1, 2], [0, 3, 4], [0, 5], [1], [1], [2]],
    "station_energy": [10, 7, 12, 5, 9, 8],
    "planned_commands": "URRDLUURDR",
    "executed_commands": "UDRRLUUDR",
    "queen_size": 8,
    "battery_energy": [8, 11, 4, 7, 6, 5],
    "target_energy": 23,
}

if __name__ == "__main__":
    solve_case("Test Case 1", test1)
    solve_case("Test Case 2", test2)
    solve_case("Test Case 3", test3)