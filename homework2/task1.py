# Task 1 - Scheduling Meetings
# a) Trace the earliest-finish-time rule by hand on meetings A–H andlist the chosen meetings.
# b) Give a set of at most 3 meetings on which "shortest meeting first" is not optimal.
# c) Complete schedule(): return the names of a maximum set of nonoverlapping meetings, in time order.

def schedule(meetings):
    """
    meetings: list of (name, start, end)
    returns: list of names of a maximum set of nonoverlapping meetings,
             in time order.
    """
    ordered = sorted(meetings, key=lambda m: (m[2], m[1], m[0]))

    chosen = []
    last_end = float("-inf")

    for name, start, end in ordered:
        if start >= last_end:
            chosen.append(name)
            last_end = end

    return chosen

meetings = [
    ("A", 1, 3), ("B", 2, 5), ("C", 4, 7), ("D", 1, 8),
    ("E", 5, 9), ("F", 8, 10), ("G", 10, 12), ("H", 11, 14),
]
print(schedule(meetings))
# ['A', 'C', 'F', 'G']