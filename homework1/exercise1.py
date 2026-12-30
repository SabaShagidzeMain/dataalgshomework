# Write reverse(s) recursively, without slicing tricks such as s[::-1] and without loops.
# reverse("recursion")  →  "noisrucer"
# State the base case, the recursive case and the recursion depth.

def reverse(s):
    if len(s) <= 1: 
        return s
    return reverse(s[1:]) + s[0]

print(reverse("recursion"))