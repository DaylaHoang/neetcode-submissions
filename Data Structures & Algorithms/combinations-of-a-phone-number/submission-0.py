
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return [] # without this, dfs(0) would save an emty string
        phone = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        curr, result = [], []

        def dfs(i):
            if i == len(digits):
                result.append("".join(curr))
                return
            # Example: i = 0, digits = "34"
            # digits[i] = "3", so letters = "def"
            letters = phone[digits[i]]
            for letter in letters:
                curr.append(letter) # Choose one letter for digits[i]
                dfs(i+1) # Choose letters for ALL remaining digit posiitons
                curr.pop() # remove this call's choice to try its next letter
        dfs(0)
        return result