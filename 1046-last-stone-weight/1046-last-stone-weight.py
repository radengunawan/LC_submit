class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        heap_max = [-s for s in stones]
        heapq.heapify(heap_max)

        while len(heap_max) > 1:
            y = -heapq.heappop(heap_max)
            x = -heapq.heappop(heap_max)
            y = y - x
            if y > 0:
                heapq.heappush(heap_max, -y)
        
        return -heap_max[0] if heap_max else 0


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna