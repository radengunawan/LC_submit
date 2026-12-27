class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # normal / min heap
        # heapify? no, push one by one, capped heap with size k

        normal_heap = []

        for num in nums:
            heapq.heappush(normal_heap, num)
            if len(normal_heap) > k:
                heapq.heappop(normal_heap)
        
        return normal_heap[0]
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna