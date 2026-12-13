'''
1. sort nums so equal values are adjacent
2. dfs(start): build subsets using positions start and later
3. save curr: every partial selection is a valid subset
4. Try each next position:
    - Skip equal choices within this call
    - Choose nums[i]
    - Recurse from i + 1 so this position cannot be reused
    - Undo the choice before trying the next position
'''

class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        curr, result = [], []
        
        def dfs(start):
            # Every selection, including [], us a valid subset
            result.append(curr.copy())
            for i in range(start, len(nums)):
                # Equal next choice would create identical branches
                if i > start and nums[i] == nums[i - 1]:
                    continue
                curr.append(nums[i])
                dfs(i + 1) # Continue after this position
                curr.pop() # restore curr for the next choice

        dfs(0)
        return result
