# generate(n) returns every string of n pairs of correctly nested parentheses.
# generate(3)  →  ((())), (()()), (())(), ()(()), ()()()
# Hint: track the numbers of opening and closing brackets used so far. generate(4) has 14 strings.

def generate(n):
    results = []

    def build(current, open_used, close_used):
        # base case: all n pairs placed
        if len(current) == 2 * n:
            results.append(current)
            return
        if open_used < n:
            build(current + "(", open_used + 1, close_used)
        if close_used < open_used:
            build(current + ")", open_used, close_used + 1)

    build("", 0, 0)
    return results

print(generate(3))