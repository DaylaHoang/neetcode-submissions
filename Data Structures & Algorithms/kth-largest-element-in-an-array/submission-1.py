'''
1. Create a min-heap
2. Push each number
3. If size > k, remove the smallest
4. Return the root

'''
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        return heapq.nlargest(k, nums)[-1]