# Smart Logistics Platform — Optimization, Forecasting, and Resource Planning

import math
from collections import defaultdict

data = {
    "cities": ["Metropolis", "Gotham", "Star City", "Central City", "Smallville"],
    "roads": [
        {"from": "Metropolis", "to": "Gotham",       "distance": 10},
        {"from": "Metropolis", "to": "Star City",    "distance": 15},
        {"from": "Gotham",     "to": "Central City", "distance": 12},
        {"from": "Star City",  "to": "Central City", "distance": 8},
        {"from": "Central City","to": "Smallville",  "distance": 9},
        {"from": "Smallville", "to": "Metropolis",   "distance": 20},
    ],
}

cities = data["cities"]
roads = data["roads"]

adj = defaultdict(dict)
for r in roads:
    adj[r["from"]][r["to"]] = r["distance"]
    adj[r["to"]][r["from"]] = r["distance"]

def nearest_neighbor(start, adj):
    unvisited = set(adj.keys()) - {start}
    route = [start]
    cur = start
    total = 0
    while unvisited:
        nxt = min(unvisited, key=lambda x: adj[cur].get(x, math.inf))
        if adj[cur].get(nxt, math.inf) == math.inf:
            # disconnected graph — cannot continue
            break
        total += adj[cur][nxt]
        route.append(nxt)
        unvisited.remove(nxt)
        cur = nxt
    total += adj[cur].get(start, 0)
    route.append(start)
    return route, total

route, cost = nearest_neighbor("Metropolis", adj)
print("NN tour:", route, "cost:", cost)