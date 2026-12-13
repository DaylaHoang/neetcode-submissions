'''
1. Track curr, opened, closed
2. If both counts equal n, save the completed string
3. If opened < n:
    - Choose '(' -> recurse -> undo
4. If closed < opened:
    - Choose ')' -> recurse -> undo
'''

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        curr, result = [], []
        
        def dfs(opened, closed):
            if opened == closed == n:
                result.append("".join(curr))
                return
            if opened < n:
                curr.append("(")
                dfs(opened + 1, closed)
                curr.pop()
            if closed < opened:
                curr.append(")")
                dfs(opened, closed + 1)
                curr.pop()
        dfs(0,0)
        return result
