# Given distinct positive candidates and a target, return all combinations whose sum is the target. Each candidate may be reused.
# [2, 3, 6, 7], target 7  →  [2, 2, 3] and [7]
# Hint: pass the current index instead of index + 1 to allow reuse; sort to prune.

def count_paths(r, c):
    # base case
    if r == 1 or c == 1:
        return 1
    # recursive case
    return count_paths(r - 1, c) + count_paths(r, c - 1)

print(count_paths(2, 2))