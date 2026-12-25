class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:

        # closest = smallest = keep k smallest = max_heap

        max_heap = []

        for x,y in points:
            heapq.heappush(max_heap,(-(x**2+y**2),x,y))
            if len(max_heap) > k:
                heapq.heappop(max_heap)
        
        return [b[1:] for b in max_heap]
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna