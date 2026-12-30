#  a) Implement greedy_count and dp_count.
# b) Implement smallest_counterexample(coins): the smallest amount at which greedy uses more coins than the optimum, or None.
# c) Run it on the coin systems below and decide which of them are canonical.
# d) State the running time of dp_count in terms of n coins and amount A.

def greedy_count(coins, amount):
    """Greedy: repeatedly take the largest coin that fits."""
    coins = sorted(coins, reverse=True)
    count = 0
    for c in coins:
        while amount >= c:
            amount -= c
            count += 1
    return count if amount == 0 else float("inf")


def dp_count(coins, amount):
    """Optimal: min coins via bottom-up DP."""
    INF = float("inf")
    dp = [0] + [INF] * amount          # dp[a] = min coins for amount a
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
    return dp[amount]

def smallest_counterexample(coins):
    """
    Return the smallest amount at which greedy uses more coins than optimal,
    or None if the coin system is canonical.
    """
    coins = sorted(set(coins))
    if not coins or coins[0] != 1:
        return None                    # can't make all amounts; not canonical

    limit = coins[-1] + coins[-2] if len(coins) >= 2 else coins[-1]

    for amount in range(1, limit + 1):
        g = greedy_count(coins, amount)
        o = dp_count(coins, amount)
        if g > o:
            return amount
    return None

systems = [
    [1, 5, 10, 25],
    [1, 3, 4],
    [1, 7, 10],
    [1, 10, 25],
    [1, 5, 10, 20, 25],
    [1, 2, 5],
]

for coins in systems:
    ce = smallest_counterexample(coins)
    verdict = "canonical" if ce is None else f"NOT canonical  (first fails at {ce})"
    print(f"{coins}: {verdict}")