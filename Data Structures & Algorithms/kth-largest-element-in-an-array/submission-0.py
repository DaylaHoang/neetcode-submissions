'''
1. Create a min-heap
2. Push each number
3. If size > k, remove the smallest
4. Return the root

'''
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []
        for num in nums:
            heapq.heappush(heap, num)
            if len(heap) > k:
                heapq.heappop(heap) # Remove the smallest to keep k largest values
        return heap[0]