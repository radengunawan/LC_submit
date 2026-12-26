class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        # a heap that keep k largest, return kth: min heap(normal PY heap)
        # need heapify? no, push one by one

        min_heap = []

        for num in nums:
            heapq.heappush(min_heap, num)
            if len(min_heap) > k:
                heapq.heappop(min_heap)
        
        return min_heap[0]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna