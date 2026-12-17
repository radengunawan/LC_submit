class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # keep small distance inside a heap: MAX HEAP with capped k
        # push one by one better than heapify

        heap_max = []
        
        for x,y in points:
            distance = x**2 + y**2
            heapq.heappush(heap_max, (-distance,x,y))
            if len(heap_max) > k:
                heapq.heappop(heap_max)
        
        return [b[1:] for b in heap_max]


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna