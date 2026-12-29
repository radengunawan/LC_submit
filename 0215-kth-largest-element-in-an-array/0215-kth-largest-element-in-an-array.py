class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # heapify? no, need capped heap, push one by one or heappushpop
        # largest element heap: kick min / normal heap
        # no sorting

        normal_heap = []
        for num in nums:
            heapq.heappush(normal_heap, num)
            if len(normal_heap) > k:
                heapq.heappop(normal_heap)
        
        return normal_heap[0]
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna