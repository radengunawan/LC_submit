class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # keep small distance inside a heap: MAX HEAP with capped k
        # push one by one better than heapify

        max_heap = []
        for x,y in points:
            heapq.heappush(max_heap,(-(x**2+y**2),x,y))
            if len(max_heap) > k:
                heapq.heappop(max_heap)
        
        return [s[1:] for s in max_heap]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna