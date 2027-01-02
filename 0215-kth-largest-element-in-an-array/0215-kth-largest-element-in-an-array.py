class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # kth largest in sorted order
        # heap with size k, keep large values: normal/min heap, peek the top
        # heapify? no, push one by one and pop
        heap_min = []
        for num in nums:
            if len(heap_min) < k:
                heapq.heappush(heap_min, num)
            else:
                heapq.heappushpop(heap_min, num)
        
        return heap_min[0]
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna