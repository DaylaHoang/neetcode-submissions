'''
1. Maintain a current permutation and a set of used numbers
2. If the permutation contains all numbers, save a copy
3. Iterate through all numbers and skip those already used
4. Choose an unused number and recursibely explore
5. Undo the choice to explore other possibilities
'''
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result, curr = [], []
        used = set() # Track numbers already selected

        def dfs():
            # Base case: all numbers have been selected
            if len(curr) == len(nums):
                result.append(curr.copy())
                return # Finished this brand and return to parent
            for num in nums:
                if num in used:
                    continue # skip numbers already in curr
                curr.append(num) # Choose the number
                used.add(num) # Mark it as used
                dfs() # Explore the next position
                curr.pop() # Undo the choice
                used.remove(num) # Make the number available again
        dfs()
        return result

        result, curr = [], []
        used = set()
        def dfs():
            if len(curr) == len(nums):
                result.append(curr.copy())
                return # Finished this branch and return to parent
            for num in nums:
                if num in used:
                    continue
                curr.append(num)
                used.add(num)
                dfs()
                curr.pop()
                used.remove(num)
        dfs()
        return result
