# Given distinct positive candidates and a target, return all combinations whose sum is the target. Each candidate may be reused.
# [2, 3, 6, 7], target 7  →  [2, 2, 3] and [7]
# Hint: pass the current index instead of index + 1 to allow reuse; sort to prune.


def combination_sum(candidates, target):
    candidates.sort() 
    results = []

    def backtrack(start, remaining, path):
        # base case: exact hit
        if remaining == 0:
            results.append(path[:])
            return
        for i in range(start, len(candidates)):
            c = candidates[i]
            if c > remaining: 
                break
            path.append(c)
            backtrack(i, remaining - c, path)
            path.pop()

    backtrack(0, target, [])
    return results


print(combination_sum([2, 3, 6, 7], 7))
