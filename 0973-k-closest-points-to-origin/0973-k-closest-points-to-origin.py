class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # Method 2 - Push all
        h = []
        for x,y in points:
            heapq.heappush(h,(x*x+y*y,x,y))

        return [heapq.heappop(h)[1:] for _ in range(k)]
      

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna