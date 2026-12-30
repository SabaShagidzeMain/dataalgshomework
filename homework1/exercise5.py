# exist(board, word) returns True if word can be traced through horizontally or vertically adjacent cells, using each cell at most once.
# A B C E
# S F C S
# A D E E


def exist(board, word):
    if not board or not board[0] or not word:
        return False
    rows, cols = len(board), len(board[0])

    def dfs(r, c, i):
        # base case: all characters matched
        if i == len(word):
            return True
        # out of bounds or wrong character → dead end
        if (r < 0 or r >= rows or c < 0 or c >= cols
                or board[r][c] != word[i]):
            return False

        saved = board[r][c]
        board[r][c] = "#"

        found = (dfs(r + 1, c, i + 1) or
                 dfs(r - 1, c, i + 1) or
                 dfs(r, c + 1, i + 1) or
                 dfs(r, c - 1, i + 1))

        board[r][c] = saved
        return found

    for r in range(rows):
        for c in range(cols):
            if board[r][c] == word[0] and dfs(r, c, 0):
                return True
    return False

board = [["A","B","C","E"],
         ["S","F","C","S"],
         ["A","D","E","E"]]

print(exist(board, "ABCCED"))   
print(exist(board, "ABCESEEEFS"))