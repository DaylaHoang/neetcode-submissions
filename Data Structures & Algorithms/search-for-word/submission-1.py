'''
1. Try every cell as a starting position
2. dfs(r, c, i) matches words[i] at this cell
3. Reject out-of-bounds, visited, mismatching cells
4. If this matches the final character, return True
5. Mark this position as used
6. Try 4 neighbors for word[i + 1]
7. Unmark this position, then return whether any neighbor succeeded
'''
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        path = set()

        def dfs(r, c, i):
            if (r < 0 or r >= rows or c < 0 or c >= cols or (r, c) in path or board[r][c] != word[i]):
                return False
            # this cell matches the final character
            if i == len(word) - 1:
                return True 
            path.add((r, c)) # Choose this cell
            found = (
                dfs(r + 1, c, i + 1)
                or dfs(r - 1, c, i + 1)
                or dfs(r, c + 1, i + 1)
                or dfs(r, c - 1, i + 1)
            )
            path.remove((r, c)) # Undo before returning
            return found
        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        return False