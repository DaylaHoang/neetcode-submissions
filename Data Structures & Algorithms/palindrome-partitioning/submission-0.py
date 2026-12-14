'''
1. dfs(start): partition the suffix beginning at start
2. if start == len(s), save a copy of curr
3. Try every possible end for the next piece
4. Skip the piece if it isn't a palindrome
5. Choose the piece
6. Recurse from end + 1: the first unused character
7. Remove the piece before trying another end
'''

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        curr, result = [], []
        def dfs(start):
            if start == len(s):
                result.append(curr.copy())
                return
            for end in range(start, len(s)):
                piece = s[start:end + 1]
                if piece != piece[::-1]:
                    continue
                curr.append(piece)
                dfs(end + 1)
                curr.pop()
        dfs(0)
        return result
        