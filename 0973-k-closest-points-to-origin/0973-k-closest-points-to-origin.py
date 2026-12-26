class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:

        # heap with SMALLEST distance: MAX HEAP
        # no need entire point, keep heap w size k

        max_heap = []

        for x,y in points:
            heapq.heappush(max_heap,(-(x**2+y**2),x,y))
            if len(max_heap) > k:
                heapq.heappop(max_heap)
        
        return [[x,y] for _,x,y in max_heap]
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna