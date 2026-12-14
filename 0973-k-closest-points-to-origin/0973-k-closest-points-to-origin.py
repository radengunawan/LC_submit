class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        h_max = []
        for x,y in points:
            heapq.heappush(h_max, (-(x*x+y*y), x, y))
            if len(h_max) > k:
                heapq.heappop(h_max)
        
        return [[x,y] for _,x,y in h_max]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna